import json, platform, shutil, subprocess, sys
from pathlib import Path

try:
	import psutil
except ImportError:
	print("Please: pip install psutil")
	sys.exit(1)


def is_windows():
	return platform.system() == "Windows"


def is_mac():
	return platform.system() == "Darwin"


def is_linux():
	return platform.system() == "Linux"


def get_storage():
	usage = shutil.disk_usage("/")
	total_gb = round(usage.total / (1024 ** 3), 1)
	free_gb = round(usage.free / (1024 ** 3), 1)
	storage_type = "Unknown"

	try:
		if is_linux():
			import glob
			for dev in glob.glob("/sys/block/*/queue/rotational"):
				with open(dev) as f:
					if f.read().strip() == "0":
						storage_type = "SSD"
						break
			if storage_type == "Unknown":
				storage_type = "HDD"
		elif is_mac():
			out = subprocess.check_output(["/usr/sbin/diskutil", "info", "/"]).decode(errors="ignore")
			storage_type = "SSD" if "Solid State" in out else "HDD" if "Rotational" in out else "Unknown"
		elif is_windows():
			cmd = ["powershell", "-NoProfile", "-Command", "Get-PhysicalDisk | Select MediaType | Format-List"]
			out = subprocess.check_output(cmd).decode(errors="ignore")
			storage_type = "SSD" if "SSD" in out else "HDD" if "HDD" in out else "Unknown"
	except Exception:
		pass

	return {
		"primary_storage_type": storage_type,
		"primary_storage_total_gb": total_gb,
		"primary_storage_free_gb": free_gb,
	}


def get_gpu_info():
	gpu_model = None
	vram_mb = None
	directx = None

	try:
		if is_windows():
			tmp = str(Path.home() / "dxdiag.txt")
			subprocess.check_call(["dxdiag", "/t", tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
			text = Path(tmp).read_text(errors="ignore")
			try:
				Path(tmp).unlink(missing_ok=True)
			except Exception:
				pass
			for line in text.splitlines():
				if "Card name:" in line and not gpu_model:
					gpu_model = line.split(":", 1)[1].strip()
				if "Display Memory" in line and "VRAM" in line and vram_mb is None:
					import re
					m = re.search(r"(\d+)\s*MB", line)
					if m:
						vram_mb = int(m.group(1))
				if "DirectX Version:" in line and not directx:
					directx = line.split(":", 1)[1].strip()
		elif is_mac():
			out = subprocess.check_output(["system_profiler", "SPDisplaysDataType", "-json"]).decode()
			import json as _json
			d = _json.loads(out)
			gpus = d.get("SPDisplaysDataType", [])
			if gpus:
				gpu_model = gpus[0].get("sppci_model")
				vram_mb = gpus[0].get("spdisplays_vram_shared") or gpus[0].get("spdisplays_vram")
				if isinstance(vram_mb, str):
					import re
					m = re.search(r"(\d+)\s*GB", vram_mb)
					if m:
						vram_mb = int(m.group(1)) * 1024
			directx = None
		elif is_linux():
			try:
				out = subprocess.check_output(["glxinfo", "-B"]).decode(errors="ignore")
				for line in out.splitlines():
					if "Device:" in line and not gpu_model:
						gpu_model = line.split(":", 1)[1].strip()
			except Exception:
				out = subprocess.check_output(["bash", "-lc", "lspci | grep -i 'vga|3d|display'"]).decode(errors="ignore")
				gpu_model = out.strip()
			directx = None
	except Exception:
		pass

	return {
		"gpu_model": gpu_model or "Unknown",
		"gpu_vram_mb": vram_mb or None,
		"directx_version": directx,
	}


def get_cpu_info():
	cpu = platform.processor() or platform.uname().processor
	try:
		cores = psutil.cpu_count(logical=False) or 0
		threads = psutil.cpu_count(logical=True) or 0
	except Exception:
		cores, threads = 0, 0
	return {"cpu_model": cpu or "Unknown", "cpu_cores": cores, "cpu_threads": threads}


def get_ram_mb():
	return int(psutil.virtual_memory().total / (1024 ** 2))


def collect_specs():
	os_name = platform.system()
	os_version = platform.version()
	data = {
		"os_name": os_name,
		"os_version": os_version,
		"ram_mb": get_ram_mb(),
		**get_cpu_info(),
		**get_gpu_info(),
		**get_storage(),
	}
	return data


if __name__ == "__main__":
	specs = collect_specs()
	print(json.dumps(specs, indent=2))
	# Optionally POST to server:
	# import requests
	# requests.post("http://localhost:5000/api/ingest", json=specs, timeout=10)


