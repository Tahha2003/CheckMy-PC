from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)


# Minimal embedded requirements (expand in DB in real app)

SOFTWARE = [
	{
		"slug": "ms_office",
		"name": "Microsoft Office",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 2000, "gpu_mark": 0,    "ram_mb": 4096,  "vram_mb": 0,    "storage_free_gb": 4},
			"recommended": {"cpu_mark": 4000, "gpu_mark": 0,  "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 8},
		},
		"weights": {"cpu": 0.5, "gpu": 0.0, "ram": 0.4, "storage": 0.1},
	},
	{
		"slug": "photoshop",
		"name": "Adobe Photoshop",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 3000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 8000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.35, "gpu": 0.35, "ram": 0.2, "storage": 0.1},
	},
	{
		"slug": "illustrator",
		"name": "Adobe Illustrator",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 3500, "gpu_mark": 2500, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 6000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
		},
		"weights": {"cpu": 0.4, "gpu": 0.25, "ram": 0.25, "storage": 0.1},
	},
	{
		"slug": "premiere_pro",
		"name": "Adobe Premiere Pro",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 8000,  "gpu_mark": 7000,  "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 15000, "gpu_mark": 12000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.3, "gpu": 0.45, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "after_effects",
		"name": "Adobe After Effects",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 9000,  "gpu_mark": 6000,  "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 16000, "gpu_mark": 10000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.4, "gpu": 0.35, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "lightroom",
		"name": "Adobe Lightroom Classic",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 3000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.4, "gpu": 0.3, "ram": 0.2, "storage": 0.1},
	},
	{
		"slug": "autocad",
		"name": "AutoCAD",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 10000, "gpu_mark": 8000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 30},
		},
		"weights": {"cpu": 0.35, "gpu": 0.35, "ram": 0.2, "storage": 0.1},
	},
	{
		"slug": "revit",
		"name": "Autodesk Revit",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 5000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 30},
			"recommended": {"cpu_mark": 12000, "gpu_mark": 9000, "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 50},
		},
		"weights": {"cpu": 0.4, "gpu": 0.35, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "blender",
		"name": "Blender",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 7000,  "gpu_mark": 7000,  "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 13000, "gpu_mark": 12000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "sketchup",
		"name": "SketchUp",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 3000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 5},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 10},
		},
		"weights": {"cpu": 0.35, "gpu": 0.35, "ram": 0.2, "storage": 0.1},
	},
	{
		"slug": "solidworks",
		"name": "SolidWorks",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 6000, "gpu_mark": 6000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 11000, "gpu_mark": 10000, "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.35, "gpu": 0.4, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "unity",
		"name": "Unity Editor",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 7000,  "gpu_mark": 6000,  "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 12000, "gpu_mark": 9000,  "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.3, "gpu": 0.45, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "unreal_engine",
		"name": "Unreal Engine",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 10000, "gpu_mark": 10000, "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 16000, "gpu_mark": 15000, "ram_mb": 49152, "vram_mb": 8192, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.3, "gpu": 0.5, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "davinci_resolve",
		"name": "DaVinci Resolve",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 9000,  "gpu_mark": 9000,  "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 15000, "gpu_mark": 14000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.25, "gpu": 0.55, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "3ds_max",
		"name": "Autodesk 3ds Max",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 30},
			"recommended": {"cpu_mark": 13000, "gpu_mark": 11000, "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 60},
		},
		"weights": {"cpu": 0.35, "gpu": 0.4, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "maya",
		"name": "Autodesk Maya",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 30},
			"recommended": {"cpu_mark": 13000, "gpu_mark": 11000, "ram_mb": 32768, "vram_mb": 6144, "storage_free_gb": 60},
		},
		"weights": {"cpu": 0.35, "gpu": 0.4, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "fusion_360",
		"name": "Autodesk Fusion 360",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 3000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
		},
		"weights": {"cpu": 0.4, "gpu": 0.35, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "android_studio",
		"name": "Android Studio",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 6000, "gpu_mark": 0,    "ram_mb": 16384, "vram_mb": 0,    "storage_free_gb": 20},
			"recommended": {"cpu_mark": 10000, "gpu_mark": 0,  "ram_mb": 32768, "vram_mb": 0,    "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.55, "gpu": 0.0, "ram": 0.35, "storage": 0.1},
	},
	{
		"slug": "visual_studio",
		"name": "Visual Studio",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 0,    "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 15},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 0,  "ram_mb": 16384, "vram_mb": 0,    "storage_free_gb": 30},
		},
		"weights": {"cpu": 0.55, "gpu": 0.0, "ram": 0.35, "storage": 0.1},
	},
	{
		"slug": "vscode",
		"name": "VS Code",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 1500, "gpu_mark": 0,   "ram_mb": 4096,  "vram_mb": 0,   "storage_free_gb": 2},
			"recommended": {"cpu_mark": 3000, "gpu_mark": 0, "ram_mb": 8192,  "vram_mb": 0,   "storage_free_gb": 4},
		},
		"weights": {"cpu": 0.5, "gpu": 0.0, "ram": 0.4, "storage": 0.1},
	},
	{
		"slug": "chrome_heavy",
		"name": "Google Chrome (Heavy Tabs)",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 2500, "gpu_mark": 0,    "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 2},
			"recommended": {"cpu_mark": 5000, "gpu_mark": 0,  "ram_mb": 16384, "vram_mb": 0,    "storage_free_gb": 4},
		},
		"weights": {"cpu": 0.4, "gpu": 0.0, "ram": 0.5, "storage": 0.1},
	},
	{
		"slug": "obs_studio",
		"name": "OBS Studio (1080p Streaming)",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 6000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 5},
			"recommended": {"cpu_mark": 10000, "gpu_mark": 8000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 10},
		},
		"weights": {"cpu": 0.4, "gpu": 0.4, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "zoom",
		"name": "Zoom (HD Meetings)",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 2500, "gpu_mark": 0,    "ram_mb": 4096,  "vram_mb": 0,    "storage_free_gb": 1},
			"recommended": {"cpu_mark": 5000, "gpu_mark": 0,  "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 2},
		},
		"weights": {"cpu": 0.6, "gpu": 0.0, "ram": 0.3, "storage": 0.1},
	},
	{
		"slug": "figma_desktop",
		"name": "Figma Desktop",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 3000, "gpu_mark": 0,    "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 2},
			"recommended": {"cpu_mark": 6000, "gpu_mark": 0,  "ram_mb": 16384, "vram_mb": 0,    "storage_free_gb": 4},
		},
		"weights": {"cpu": 0.5, "gpu": 0.0, "ram": 0.4, "storage": 0.1},
	},
	{
		"slug": "illustration_affinity",
		"name": "Affinity Designer",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 3500, "gpu_mark": 2500, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 6000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
		},
		"weights": {"cpu": 0.4, "gpu": 0.3, "ram": 0.2, "storage": 0.1},
	},
	{
		"slug": "coreldraw",
		"name": "CorelDRAW",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 3500, "gpu_mark": 2000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 6000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 20},
		},
		"weights": {"cpu": 0.4, "gpu": 0.25, "ram": 0.25, "storage": 0.1},
	},
	{
		"slug": "notion",
		"name": "Notion",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 1500, "gpu_mark": 0,    "ram_mb": 4096,  "vram_mb": 0,    "storage_free_gb": 1},
			"recommended": {"cpu_mark": 3000, "gpu_mark": 0,  "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 2},
		},
		"weights": {"cpu": 0.5, "gpu": 0.0, "ram": 0.4, "storage": 0.1},
	},
	{
		"slug": "powershell_dev",
		"name": "PowerShell Dev Workloads",
		"category": "software",
		"requirements": {
			"minimum":  {"cpu_mark": 2500, "gpu_mark": 0,    "ram_mb": 4096,  "vram_mb": 0,    "storage_free_gb": 2},
			"recommended": {"cpu_mark": 5000, "gpu_mark": 0,  "ram_mb": 8192,  "vram_mb": 0,    "storage_free_gb": 4},
		},
		"weights": {"cpu": 0.55, "gpu": 0.0, "ram": 0.35, "storage": 0.1},
	},
	# Games (20+)
	{
		"slug": "cyberpunk_2077",
		"name": "Cyberpunk 2077",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 8000,  "gpu_mark": 9000,  "ram_mb": 12288, "vram_mb": 6144, "storage_free_gb": 70},
			"recommended": {"cpu_mark": 14000, "gpu_mark": 14000, "ram_mb": 16384, "vram_mb": 8192, "storage_free_gb": 90},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "gta_v",
		"name": "GTA V",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 90},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 8000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 100},
		},
		"weights": {"cpu": 0.3, "gpu": 0.5, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "fortnite",
		"name": "Fortnite",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 30},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.25, "gpu": 0.55, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "cs2",
		"name": "Counter-Strike 2",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 30},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 40},
		},
		"weights": {"cpu": 0.35, "gpu": 0.4, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "valorant",
		"name": "Valorant",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 2500, "gpu_mark": 2500, "ram_mb": 4096,  "vram_mb": 1024, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 5000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 15},
		},
		"weights": {"cpu": 0.35, "gpu": 0.35, "ram": 0.25, "storage": 0.05},
	},
	{
		"slug": "rdr2",
		"name": "Red Dead Redemption 2",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 9000,  "gpu_mark": 9000,  "ram_mb": 12288, "vram_mb": 6144, "storage_free_gb": 120},
			"recommended": {"cpu_mark": 14000, "gpu_mark": 13000, "ram_mb": 16384, "vram_mb": 8192,  "storage_free_gb": 150},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "elden_ring",
		"name": "Elden Ring",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 8000, "ram_mb": 12288, "vram_mb": 4096, "storage_free_gb": 60},
			"recommended": {"cpu_mark": 11000, "gpu_mark": 12000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "warzone",
		"name": "Call of Duty: Warzone",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 120},
			"recommended": {"cpu_mark": 14000, "gpu_mark": 14000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 150},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "apex_legends",
		"name": "Apex Legends",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 6000, "ram_mb": 8192,  "vram_mb": 4096, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 60},
		},
		"weights": {"cpu": 0.3, "gpu": 0.5, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "minecraft_shaders",
		"name": "Minecraft (Java + Shaders)",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 4096, "storage_free_gb": 10},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 20},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "forza_horizon_5",
		"name": "Forza Horizon 5",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 9000,  "gpu_mark": 9000,  "ram_mb": 12288, "vram_mb": 6144, "storage_free_gb": 120},
			"recommended": {"cpu_mark": 13000, "gpu_mark": 13000, "ram_mb": 16384, "vram_mb": 8192, "storage_free_gb": 120},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "ea_fc_24",
		"name": "EA FC 24 (FIFA 24)",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 3072, "storage_free_gb": 50},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 60},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "witcher3_nextgen",
		"name": "The Witcher 3 (Next-Gen)",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 8000, "ram_mb": 12288, "vram_mb": 6144, "storage_free_gb": 50},
			"recommended": {"cpu_mark": 11000, "gpu_mark": 12000, "ram_mb": 16384, "vram_mb": 8192, "storage_free_gb": 70},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "starfield",
		"name": "Starfield",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 12000, "gpu_mark": 12000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 125},
			"recommended": {"cpu_mark": 16000, "gpu_mark": 15000, "ram_mb": 32768, "vram_mb": 8192,  "storage_free_gb": 150},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "hogwarts_legacy",
		"name": "Hogwarts Legacy",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 9000, "gpu_mark": 10000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 85},
			"recommended": {"cpu_mark": 14000, "gpu_mark": 14000, "ram_mb": 32768, "vram_mb": 8192, "storage_free_gb": 100},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "rainbow_six_siege",
		"name": "Rainbow Six Siege",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 8000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 50},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "overwatch_2",
		"name": "Overwatch 2",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 5000, "gpu_mark": 5000, "ram_mb": 8192,  "vram_mb": 3072, "storage_free_gb": 50},
			"recommended": {"cpu_mark": 9000, "gpu_mark": 9000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 60},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
	{
		"slug": "dota2",
		"name": "Dota 2",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 3000, "gpu_mark": 3000, "ram_mb": 4096,  "vram_mb": 2048, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 6000, "gpu_mark": 6000, "ram_mb": 8192,  "vram_mb": 3072, "storage_free_gb": 30},
		},
		"weights": {"cpu": 0.35, "gpu": 0.4, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "league_of_legends",
		"name": "League of Legends",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 2500, "gpu_mark": 2500, "ram_mb": 4096,  "vram_mb": 1024, "storage_free_gb": 20},
			"recommended": {"cpu_mark": 5000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 2048, "storage_free_gb": 30},
		},
		"weights": {"cpu": 0.4, "gpu": 0.35, "ram": 0.2, "storage": 0.05},
	},
	{
		"slug": "pubg",
		"name": "PUBG: Battlegrounds",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 7000, "gpu_mark": 8000, "ram_mb": 12288, "vram_mb": 4096, "storage_free_gb": 60},
			"recommended": {"cpu_mark": 11000, "gpu_mark": 11000, "ram_mb": 16384, "vram_mb": 6144, "storage_free_gb": 80},
		},
		"weights": {"cpu": 0.3, "gpu": 0.55, "ram": 0.1, "storage": 0.05},
	},
	{
		"slug": "genshin_impact",
		"name": "Genshin Impact",
		"category": "game",
		"requirements": {
			"minimum":  {"cpu_mark": 4000, "gpu_mark": 4000, "ram_mb": 8192,  "vram_mb": 3072, "storage_free_gb": 40},
			"recommended": {"cpu_mark": 8000, "gpu_mark": 7000, "ram_mb": 16384, "vram_mb": 4096, "storage_free_gb": 50},
		},
		"weights": {"cpu": 0.35, "gpu": 0.45, "ram": 0.15, "storage": 0.05},
	},
]


def estimate_cpu_mark(cpu_model: str, cores: int, threads: int) -> int:
	base = 1500
	base += cores * 1000
	base += max(0, threads - cores) * 250
	name = (cpu_model or "").lower()
	if "i7" in name or "ryzen 7" in name:
		base += 2000
	if "i5" in name or "ryzen 5" in name:
		base += 1000
	return base


def estimate_gpu_mark(gpu_model: str) -> int:
	name = (gpu_model or "").lower()
	if "rtx" in name: return 12000
	if "gtx 16" in name: return 7000
	if "gtx 10" in name: return 5000
	if "radeon rx 6" in name: return 9000
	if "intel iris" in name or "uhd" in name: return 1500
	return 2500


def ratio(numer, denom):
	if not denom or denom <= 0: return 1.0
	return max(0.0, float(numer) / float(denom))


def analyze(specs: dict):
	cpu_mark = estimate_cpu_mark(specs.get("cpu_model", ""), specs.get("cpu_cores", 0), specs.get("cpu_threads", 0))
	gpu_mark = estimate_gpu_mark(specs.get("gpu_model", ""))
	ram_mb = specs.get("ram_mb", 0)
	vram_mb = specs.get("gpu_vram_mb") or 0
	storage_free_gb = specs.get("primary_storage_free_gb", 0)
	storage_type = specs.get("primary_storage_type", "Unknown")

	results = []
	for s in SOFTWARE:
		req_min = s["requirements"]["minimum"]
		req_rec = s["requirements"]["recommended"]
		weights = s["weights"]

		dims_user = {
			"cpu": cpu_mark, "gpu": gpu_mark, "ram": ram_mb, "vram": vram_mb, "storage": storage_free_gb
		}
		dims_min = {
			"cpu": req_min["cpu_mark"], "gpu": req_min["gpu_mark"], "ram": req_min["ram_mb"],
			"vram": req_min["vram_mb"], "storage": req_min["storage_free_gb"]
		}
		dims_rec = {
			"cpu": req_rec["cpu_mark"], "gpu": req_rec["gpu_mark"], "ram": req_rec["ram_mb"],
			"vram": req_rec["vram_mb"], "storage": req_rec["storage_free_gb"]
		}

		score_min = (ratio(dims_user["cpu"], dims_min["cpu"]) * weights["cpu"] +
				 ratio(dims_user["gpu"], dims_min["gpu"]) * weights["gpu"] +
				 ratio(dims_user["ram"], dims_min["ram"]) * weights["ram"] +
				 ratio(dims_user["storage"], dims_min["storage"]) * weights["storage"]) 
		score_rec = (ratio(dims_user["cpu"], dims_rec["cpu"]) * weights["cpu"] +
				 ratio(dims_user["gpu"], dims_rec["gpu"]) * weights["gpu"] +
				 ratio(dims_user["ram"], dims_rec["ram"]) * weights["ram"] +
				 ratio(dims_user["storage"], dims_rec["storage"]) * weights["storage"]) 

		meets_rec = all([
			dims_user["cpu"] >= dims_rec["cpu"],
			dims_user["gpu"] >= dims_rec["gpu"],
			dims_user["ram"] >= dims_rec["ram"],
			dims_user["storage"] >= dims_rec["storage"],
			dims_user["vram"] >= dims_rec["vram"],
		])
		meets_min = all([
			dims_user["cpu"] >= dims_min["cpu"],
			dims_user["gpu"] >= dims_min["gpu"],
			dims_user["ram"] >= dims_min["ram"],
			dims_user["storage"] >= dims_min["storage"],
			dims_user["vram"] >= dims_min["vram"],
		])

		if meets_rec:
			status = "runs_smoothly"
		elif meets_min:
			status = "might_struggle"
		else:
			status = "upgrade_needed"

		bottlenecks = []
		if dims_user["cpu"] < dims_rec["cpu"]: bottlenecks.append({"dim": "cpu", "gap": dims_rec["cpu"] - dims_user["cpu"]})
		if dims_user["gpu"] < dims_rec["gpu"]: bottlenecks.append({"dim": "gpu", "gap": dims_rec["gpu"] - dims_user["gpu"]})
		if dims_user["ram"] < dims_rec["ram"]: bottlenecks.append({"dim": "ram", "gap": dims_rec["ram"] - dims_user["ram"]})
		if dims_user["vram"] < dims_rec["vram"]: bottlenecks.append({"dim": "vram", "gap": dims_rec["vram"] - dims_user["vram"]})
		if dims_user["storage"] < dims_rec["storage"]: bottlenecks.append({"dim": "storage", "gap": dims_rec["storage"] - dims_user["storage"]})

		suggestions = []
		for b in bottlenecks:
			if b["dim"] == "ram":
				add_mb = max(0, dims_rec["ram"] - dims_user["ram"])
				suggestions.append({"action": f"Add {max(1, add_mb // 1024)} GB RAM", "approx_cost_usd": 25 * (max(1, add_mb // 1024)) / 8 * 8})
			elif b["dim"] == "storage":
				target = max(dims_rec["storage"], 50)
				suggestions.append({"action": f"Free up space or add SSD to have ≥ {target} GB free", "approx_cost_usd": 50})
			elif b["dim"] == "gpu":
				suggestions.append({"action": "Upgrade GPU to mid-range (e.g., RTX 3060 / RX 6600)", "approx_cost_usd": 220})
			elif b["dim"] == "cpu":
				suggestions.append({"action": "Upgrade CPU or platform (check socket compatibility)", "approx_cost_usd": 200})
			elif b["dim"] == "vram":
				suggestions.append({"action": "Choose GPU with ≥ recommended VRAM", "approx_cost_usd": 0})

		# Quality of life: HDD → SSD if not SSD
		if storage_type != "SSD":
			suggestions.append({"action": "Upgrade system drive to SSD for faster load times", "approx_cost_usd": 40})

		results.append({
			"software": s["name"],
			"slug": s.get("slug"),
			"category": s.get("category", "software"),
			"status": status,
			"score_min": round(score_min, 2),
			"score_rec": round(score_rec, 2),
			"bottlenecks": bottlenecks,
			"suggested_upgrades": suggestions,
		})

	return {
		"analyzed_at": datetime.utcnow().isoformat() + "Z",
		"summary": {
			"runs_smoothly": [r["software"] for r in results if r["status"] == "runs_smoothly"],
			"might_struggle": [r["software"] for r in results if r["status"] == "might_struggle"],
			"upgrade_needed": [r["software"] for r in results if r["status"] == "upgrade_needed"],
		},
		"details": results,
	}


@app.post("/api/ingest")
def ingest():
	specs = request.get_json(force=True, silent=True) or {}
	return jsonify(analyze(specs))


@app.get("/")
def root():
	return app.send_static_file("index.html")


if __name__ == "__main__":
	app.run(port=5000, debug=True)


