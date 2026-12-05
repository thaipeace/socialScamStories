# -*- coding: utf-8 -*-
"""
Cross-Machine Auto Hardware Profile (`03_ENGINE/hw_profile.py`)
Tự động nhận diện phần cứng giữa các máy dùng chung repo (Mac Apple Silicon ↔ ThinkPad L480 Windows/CPU)
để mở khóa toàn lực GPU/đa nhân trên máy mạnh và TỰ ĐỘNG hạ cấp an toàn về chuẩn Level 3 trên L480
mà không cần sửa `episode.json`.

Hỗ trợ ép cấu hình kiểm thử hoặc ghi đè thủ công qua biến môi trường `VCH_HW_PROFILE` hoặc cờ `--profile`:
  - `auto` (mặc định): tự nhận diện phần cứng thật
  - `l480` / `dual16gb_cpu_l480`: ép về chuẩn an toàn ThinkPad L480 (4 workers, Level 3 CPU-only)
  - `apple_max` / `apple_silicon_max`: chuẩn Apple Silicon >= 32GB Unified Memory & >= 12 cores (VD: M5 Max 36GB)
  - `apple_pro` / `apple_silicon_pro`: chuẩn Apple Silicon 16–31GB Unified Memory
  - `workstation` / `cpu_workstation`: máy CPU nhiều nhân >= 8C & >= 24GB RAM (không có Metal/CUDA)
"""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from typing import Any

# Trần tuyệt đối dùng chung toàn dự án (tập dựng trên M5 Max với 5–6 lớp parallax vẫn hợp lệ khi mở trên L480:
# L480 sẽ cảnh báo & tự cắt gọn an toàn về 4 lớp đầu thay vì báo lỗi chặn Gate 0/4/5).
ABSOLUTE_MAX_PARALLAX_LAYERS = 6
ABSOLUTE_MAX_PARALLAX_BLUR = 16.0

L480_EXCLUDED_HEAVY_FX: dict[str, str] = {
    "local_ai_video": (
        "Bị loại trừ theo Hardware Safety Profile (không có GPU rời / VRAM đủ lớn) "
        "-> dùng Level D nạp clip dựng sẵn từ máy mạnh hoặc hạ cấp Level B/C"
    ),
    "local_ai_lipsync": (
        "Bị loại trừ theo Hardware Safety Profile (Wav2Lip/LivePortrait/MuseTalk quá chậm trên CPU) "
        "-> dùng Living-Character 'mouth_sync' (3–4 trạng thái) + 'eye_blink' + 'eye_gaze' qua face_roi_prep.py"
    ),
    "blender_3d": (
        "Bị loại trừ theo Hardware Safety Profile (3D rendering nặng trên iGPU yếu) "
        "-> dùng Level B 2.5D Parallax + Rack Focus"
    ),
    "gpu_depth_3d": (
        "Bị loại trừ theo Hardware Safety Profile (3D depth-mesh cần GPU Metal/CUDA) "
        "-> tự hạ cấp sạch về Level B 2.5D Parallax hoặc Level A"
    ),
}

PROFILE_ALIASES: dict[str, str] = {
    "auto": "auto",
    "l480": "dual16gb_cpu_l480",
    "cpu": "dual16gb_cpu_l480",
    "safe": "dual16gb_cpu_l480",
    "dual16gb_cpu_l480": "dual16gb_cpu_l480",
    "workstation": "cpu_workstation",
    "cpu_workstation": "cpu_workstation",
    "apple_pro": "apple_silicon_pro",
    "apple_silicon_pro": "apple_silicon_pro",
    "apple_max": "apple_silicon_max",
    "m5max": "apple_silicon_max",
    "m5max_36gb": "apple_silicon_max",
    "apple_silicon_max": "apple_silicon_max",
}

VALID_PROFILE_CHOICES: tuple[str, ...] = (
    "auto",
    "l480",
    "dual16gb_cpu_l480",
    "workstation",
    "apple_pro",
    "apple_max",
)


def _detect_ram_gb() -> float:
    """Fast, zero-dependency system RAM detection in GiB (macOS, Windows, Linux)."""
    try:
        if sys.platform == "darwin":
            out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True, timeout=2).strip()
            return round(int(out) / (1024 ** 3), 1)
        if sys.platform == "win32":
            import ctypes

            class _MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            stat = _MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(_MEMORYSTATUSEX)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
                return round(stat.ullTotalPhys / (1024 ** 3), 1)
        if hasattr(os, "sysconf"):
            pages = os.sysconf("SC_PHYS_PAGES")
            page_sz = os.sysconf("SC_PAGE_SIZE")
            if pages > 0 and page_sz > 0:
                return round((pages * page_sz) / (1024 ** 3), 1)
    except Exception:  # noqa: BLE001
        pass
    return 16.0


def _detect_cpu_brand() -> str:
    """Fast CPU brand string detection (<10ms; never calls slow system_profiler)."""
    try:
        if sys.platform == "darwin":
            out = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True, timeout=2).strip()
            if out:
                return out
        if sys.platform == "win32":
            brand = os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor()
            if brand:
                return brand.strip()
        if sys.platform.startswith("linux"):
            with open("/proc/cpuinfo", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if line.lower().startswith("model name"):
                        return line.split(":", 1)[1].strip()
    except Exception:  # noqa: BLE001
        pass
    return platform.processor() or platform.machine() or "Unknown CPU"


def detect_system_info() -> dict[str, Any]:
    """Probe local host OS, CPU, RAM and GPU backend quickly (safe inside spawned workers)."""
    plat = sys.platform
    arch = (platform.machine() or "").lower()
    cpu_cnt = max(1, int(os.cpu_count() or 4))
    ram_gb = _detect_ram_gb()
    cpu_brand = _detect_cpu_brand()
    is_apple_silicon = (plat == "darwin") and (arch in ("arm64", "aarch64"))
    has_nvidia = (not is_apple_silicon) and bool(shutil.which("nvidia-smi"))
    gpu_backend = "metal" if is_apple_silicon else ("cuda" if has_nvidia else "cpu")
    return {
        "platform": plat,
        "arch": arch,
        "cpu_count": cpu_cnt,
        "cpu_brand": cpu_brand,
        "ram_gb": ram_gb,
        "is_apple_silicon": is_apple_silicon,
        "gpu_backend": gpu_backend,
    }


def _build_profile(profile_id: str, sys_info: dict[str, Any], override: bool = False) -> dict[str, Any]:
    cpu_cnt = int(sys_info["cpu_count"])
    ram_gb = float(sys_info["ram_gb"])
    brand = str(sys_info["cpu_brand"])

    if profile_id == "apple_silicon_max":
        max_w = max(8, min(16, cpu_cnt - 2 if cpu_cnt >= 10 else cpu_cnt))
        # Thực đo trên Apple M5 Max (18C CPU / 32C GPU / 36GB): 10 workers + h264_videotoolbox đạt đỉnh 212 fps (~2.1s / 450 frames)
        def_w = max(6, min(10, cpu_cnt - 6 if cpu_cnt >= 14 else max(6, cpu_cnt - 2)))
        return {
            "id": "apple_silicon_max",
            "label": f"{brand} ({cpu_cnt}C · {ram_gb:.0f}GB Unified · Metal)",
            "tier": "l4_metal_max",
            "override": override,
            "default_workers": def_w,
            "max_workers": max_w,
            "preferred_encoder_multi": "h264_videotoolbox",
            "preferred_encoder_single": "h264_videotoolbox",
            "allow_multi_hw_encoder": True,
            "max_parallax_layers": 6,
            "max_parallax_blur": 16.0,
            "parallax_oversample_cap": 1.35,
            "max_reveal_feather_px": 20,
            "max_glow_radius_frac": 0.42,
            "max_breathe_amp_px": 6.0,
            "max_breathe_scale": 0.012,
            "max_head_tilt_deg": 2.2,
            "capabilities": {
                "videotoolbox": True,
                "qsv": False,
                "gpu_fx": True,
                "depth_3d": True,
                "local_ai_lipsync": True,
                "local_ai_video": True,
                "blender_3d": True,
            },
            "excluded_heavy_fx": {},
            "system": sys_info,
        }

    if profile_id == "apple_silicon_pro":
        max_w = max(4, min(10, cpu_cnt))
        def_w = max(4, min(8, cpu_cnt - 2 if cpu_cnt >= 6 else cpu_cnt))
        return {
            "id": "apple_silicon_pro",
            "label": f"{brand} ({cpu_cnt}C · {ram_gb:.0f}GB Unified · Metal)",
            "tier": "l4_metal_pro",
            "override": override,
            "default_workers": def_w,
            "max_workers": max_w,
            "preferred_encoder_multi": "h264_videotoolbox",
            "preferred_encoder_single": "h264_videotoolbox",
            "allow_multi_hw_encoder": True,
            "max_parallax_layers": 6,
            "max_parallax_blur": 14.0,
            "parallax_oversample_cap": 1.32,
            "max_reveal_feather_px": 18,
            "max_glow_radius_frac": 0.40,
            "max_breathe_amp_px": 6.0,
            "max_breathe_scale": 0.012,
            "max_head_tilt_deg": 2.2,
            "capabilities": {
                "videotoolbox": True,
                "qsv": False,
                "gpu_fx": True,
                "depth_3d": True,
                "local_ai_lipsync": True,
                "local_ai_video": False,
                "blender_3d": True,
            },
            "excluded_heavy_fx": {
                "local_ai_video": (
                    "Cần >= 32GB Unified Memory để chạy AI I2V cục bộ an toàn (hiện ~"
                    f"{ram_gb:.0f}GB) -> dùng Level D nạp clip sẵn hoặc Level B/C"
                ),
            },
            "system": sys_info,
        }

    if profile_id == "cpu_workstation":
        max_w = max(4, min(10, cpu_cnt - 2 if cpu_cnt >= 10 else cpu_cnt))
        def_w = max(4, min(8, cpu_cnt // 2))
        return {
            "id": "cpu_workstation",
            "label": f"CPU Workstation ({cpu_cnt}T · {ram_gb:.0f}GB RAM)",
            "tier": "l3_cpu_plus",
            "override": override,
            "default_workers": def_w,
            "max_workers": max_w,
            "preferred_encoder_multi": "libx264",
            "preferred_encoder_single": "libx264",
            "allow_multi_hw_encoder": False,
            "max_parallax_layers": 5,
            "max_parallax_blur": 12.0,
            "parallax_oversample_cap": 1.30,
            "max_reveal_feather_px": 16,
            "max_glow_radius_frac": 0.38,
            "max_breathe_amp_px": 6.0,
            "max_breathe_scale": 0.012,
            "max_head_tilt_deg": 2.2,
            "capabilities": {
                "videotoolbox": False,
                "qsv": sys_info["platform"] == "win32",
                "gpu_fx": False,
                "depth_3d": False,
                "local_ai_lipsync": False,
                "local_ai_video": False,
                "blender_3d": False,
            },
            "excluded_heavy_fx": dict(L480_EXCLUDED_HEAVY_FX),
            "system": sys_info,
        }

    # Default / fallback: exact ThinkPad L480 Hardware Safety Profile (`dual16gb_cpu_l480`)
    return {
        "id": "dual16gb_cpu_l480",
        "label": "ThinkPad L480 / CPU-Only Safe Profile (4 workers · Level 3)",
        "tier": "l3_cpu",
        "override": override,
        "default_workers": 4,
        "max_workers": 4,
        "preferred_encoder_multi": "libx264",
        "preferred_encoder_single": "h264_qsv",
        "allow_multi_hw_encoder": False,
        "max_parallax_layers": 4,
        "max_parallax_blur": 8.0,
        "parallax_oversample_cap": 1.25,
        "max_reveal_feather_px": 14,
        "max_glow_radius_frac": 0.36,
        "max_breathe_amp_px": 6.0,
        "max_breathe_scale": 0.012,
        "max_head_tilt_deg": 2.2,
        "capabilities": {
            "videotoolbox": False,
            "qsv": True,
            "gpu_fx": False,
            "depth_3d": False,
            "local_ai_lipsync": False,
            "local_ai_video": False,
            "blender_3d": False,
        },
        "excluded_heavy_fx": dict(L480_EXCLUDED_HEAVY_FX),
        "system": sys_info,
    }


def resolve_hardware_profile(requested: str | None = None, sys_info: dict[str, Any] | None = None) -> dict[str, Any]:
    """Select active hardware profile automatically from host specs or via VCH_HW_PROFILE / `requested`."""
    info = sys_info if sys_info is not None else detect_system_info()
    raw = (requested if requested is not None else os.environ.get("VCH_HW_PROFILE", "auto")).strip().lower()
    canonical = PROFILE_ALIASES.get(raw, "auto")
    if canonical != "auto":
        return _build_profile(canonical, info, override=True)

    # Automatic detection: Apple Silicon tiers -> CPU Workstation -> L480 safe default
    if info["is_apple_silicon"]:
        if info["ram_gb"] >= 30.0 and info["cpu_count"] >= 12:
            return _build_profile("apple_silicon_max", info, override=False)
        if info["ram_gb"] >= 15.0:
            return _build_profile("apple_silicon_pro", info, override=False)
    elif info["cpu_count"] >= 12 and info["ram_gb"] >= 24.0:
        return _build_profile("cpu_workstation", info, override=False)
    return _build_profile("dual16gb_cpu_l480", info, override=False)


# Active profile evaluated once per process (propagated via VCH_HW_PROFILE to spawned workers)
ACTIVE_PROFILE: dict[str, Any] = resolve_hardware_profile()


def refresh_active_profile(requested: str | None = None) -> dict[str, Any]:
    """Re-resolve ACTIVE_PROFILE (e.g., when CLI passes `--profile l480` before spawning workers)."""
    global ACTIVE_PROFILE
    if requested is not None:
        norm = PROFILE_ALIASES.get(requested.strip().lower(), "auto")
        if norm == "auto":
            os.environ.pop("VCH_HW_PROFILE", None)
        else:
            os.environ["VCH_HW_PROFILE"] = norm
    ACTIVE_PROFILE = resolve_hardware_profile()
    return ACTIVE_PROFILE


def can_use(capability: str, profile: dict[str, Any] | None = None) -> bool:
    """Check whether a hardware capability (gpu_fx, depth_3d, local_ai_lipsync, local_ai_video, ...) is enabled."""
    prof = profile if profile is not None else ACTIVE_PROFILE
    return bool((prof.get("capabilities") or {}).get(capability, False))


def hardware_summary(profile: dict[str, Any] | None = None) -> dict[str, Any]:
    """Compact JSON-serializable hardware summary for Gate 4/5 manifests & reports."""
    prof = profile if profile is not None else ACTIVE_PROFILE
    sys_i = prof.get("system") or {}
    return {
        "profile": prof["id"],
        "label": prof["label"],
        "tier": prof["tier"],
        "override": bool(prof.get("override", False)),
        "platform": sys_i.get("platform", sys.platform),
        "arch": sys_i.get("arch", ""),
        "cpu_brand": sys_i.get("cpu_brand", ""),
        "cpu_count": int(sys_i.get("cpu_count", 4)),
        "ram_gb": float(sys_i.get("ram_gb", 16.0)),
        "gpu_backend": sys_i.get("gpu_backend", "cpu"),
        "default_workers": int(prof["default_workers"]),
        "max_workers": int(prof["max_workers"]),
        "preferred_encoder_multi": prof["preferred_encoder_multi"],
        "capabilities": dict(prof.get("capabilities") or {}),
    }
