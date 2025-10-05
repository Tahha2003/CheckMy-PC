# 💻 PC Upgrade Recommender

Analyze your PC and get upgrade recommendations to run creative apps and games smoothly.

## ✨ Features
- 🧭 Auto spec collection via Python collector (CPU, GPU, RAM, storage type/free space, OS, DirectX on Windows)
- 🧮 Smart scoring with bottleneck detection and upgrade suggestions
- 🧰 20+ productivity/creative apps + 🎮 20+ popular games with min/recommended specs
- 🌐 Clean web UI (Tailwind) with status badges, score bar, and filters (All / Software / Games)

## 🧱 Tech Stack
- 🐍 Backend: Python + Flask
- 🔎 Collector: Python (`psutil`, system tools like `dxdiag` on Windows)
- 🎨 Frontend: HTML + Tailwind (CDN) + Vanilla JS

## ✅ Prerequisites
- Python 3.10+
- Windows PowerShell (macOS/Linux also work with minor changes)

## 🚀 Quick Start (Windows)
```powershell
cd C:\Users\DELL\Desktop\CheckmyPC
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
python app.py
```
- Open `http://localhost:5000`
- Click "Load Sample" → "Analyze" OR paste JSON from the collector and click "Analyze"

## 🧪 Collect Your Specs (Recommended)
Run on the target PC:
```powershell
python collector.py
```
Copy the printed JSON and paste it into the UI.

## 🔌 API
- POST `/api/ingest`
  - Body: specs JSON (use `collector.py` output)
  - Returns: `summary` + `details[]` with `status`, `score_min`, `score_rec`, `bottlenecks[]`, `suggested_upgrades[]`, `category`, `slug`

Example (PowerShell):
```powershell
$body = @{ os_name = "Windows"; os_version = "10.0"; cpu_model = "Intel Core i5-10400"; cpu_cores = 6; cpu_threads = 12; gpu_model = "NVIDIA GeForce GTX 1660"; gpu_vram_mb = 6144; primary_storage_type = "HDD"; primary_storage_total_gb = 1000; primary_storage_free_gb = 150; ram_mb = 8192; directx_version = "DirectX 12" } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:5000/api/ingest -Method Post -ContentType "application/json" -Body $body
```

## 🖥️ UI Tips
- 🔎 Use the filter buttons (All / Software / Games) above the results grid
- 📊 The score bar shows how close you are to recommended specs
- 💡 Cards include bottlenecks and suggested upgrades (with rough costs)

## ⚠️ Notes & Limitations
- 📏 Requirements are approximate; refine values for specific versions/vendors
- 📈 `cpu_mark`/`gpu_mark` are heuristic estimators; integrate a benchmark database for accuracy
- 🔒 Browsers can’t read detailed hardware; use `collector.py` for best results

## 🔮 Roadmap
- 🔗 Real benchmark lookup for CPU/GPU models → normalized scores
- 🗄️ Database for users, machines, specs, recommendations, feedback
- 🛒 Price sourcing for component suggestions
- 🤖 Optional ML to learn better weights from feedback/telemetry

## 📄 License
Made by Rizwan Aleem Tahha
