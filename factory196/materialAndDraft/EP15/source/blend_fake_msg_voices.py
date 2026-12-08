# -*- coding: utf-8 -*-
"""
Tạo hiệu ứng thoại 'Tiếng Bé Na lai Tiếng Nam' cho 8 câu tin nhắn giả mạo (l10, l11, l14, l15, l17, l21, l22, l25).

Cơ chế:
  - Lớp chính (0 dB): giọng thật của Bé Na (Leda, từ audio/tts_na_clean_backup/lXX.wav) lọc telephone/message nhẹ -> 100% rõ chữ tiếng Việt, người xem hiểu ngay Má Lan đang đọc tin nhắn đúng giọng con gái.
  - Lớp bóng nam đồng bộ 0ms (-5.8 dB): hạ cao độ/âm sắc trầm nam (0.675x ~ -6.8 semitones), tăng cộng hưởng ngực nam 155Hz/310Hz, cắt cao >1950Hz, trải stereo nhẹ 12ms/18ms hòa khít từng âm tiết ngay dưới giọng Bé Na -> tạo cảm giác rờn rợn 'giọng nữ lai tiếng nam' để người xem nhận ra ngay tin nhắn đang bị kẻ phòng tối giả mạo mà tuyệt đối không bị rối chữ hay chồng nhịp.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "03_ENGINE"))
from core import FFMPEG  # noqa: E402
from dsp import SR, normalize_to_dbfs, read_wav_stereo, save_wav  # noqa: E402

EP_DIR = Path(__file__).resolve().parent.parent
TTS_DIR = EP_DIR / "audio" / "tts"
NA_CLEAN_DIR = EP_DIR / "audio" / "tts_na_clean_backup"
FAKE_LINES = ["l10", "l11", "l14", "l15", "l17", "l21", "l22", "l25"]


def blend_line(lid: str) -> None:
    src = NA_CLEAN_DIR / f"{lid}.wav"
    if not src.is_file():
        raise FileNotFoundError(f"Thiếu bản gốc Bé Na sạch: {src}")
    tmp_wav = TTS_DIR / f".{lid}_blend_tmp.wav"
    cmd = [
        FFMPEG, "-y", "-i", str(src),
        "-filter_complex",
        (
            "[0:a]asplit=2[na][m0];"
            "[na]highpass=f=240,lowpass=f=5000,equalizer=f=2200:width_type=o:width=1.2:g=2.5[na_c];"
            "[m0]asetrate=48000*0.675,aresample=48000,atempo=1.4815,"
            "highpass=f=88,lowpass=f=1950,"
            "equalizer=f=155:width_type=o:width=1.2:g=5.2,"
            "equalizer=f=310:width_type=o:width=1.2:g=3.2,"
            "adelay=14|14,volume=-5.8dB[male_s];"
            "[na_c][male_s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.92[out]"
        ),
        "-map", "[out]", "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(tmp_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Keep 1-channel MONO WAV identical to gate2_tts.py master_line() so measure() reports exact duration!
    import wave, numpy as np
    with wave.open(str(tmp_wav), "rb") as wf:
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    pk = float(np.max(np.abs(raw))) + 1e-9
    target_pk = 10 ** (-3.0 / 20.0)
    raw = np.clip(raw * (target_pk / pk), -0.999, 0.999)
    out_wav = TTS_DIR / f"{lid}.wav"
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((raw * 32767.0).astype(np.int16).tobytes())
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-i", str(out_wav), "-c:a", "libmp3lame", "-b:a", "192k", str(out_wav.with_suffix(".mp3"))],
        check=True,
    )
    tmp_wav.unlink(missing_ok=True)
    dur = len(raw) / SR
    rms_db = 20 * np.log10(float(np.sqrt(np.mean(raw ** 2))) + 1e-9)
    print(f"  Blended MONO {lid}: {dur:.3f}s | peak -3.0 dBFS | rms {rms_db:.2f} dBFS")


def main() -> None:
    print(f"Blending {len(FAKE_LINES)} fake-message lines (Bé Na lead + synced dark male shadow)...")
    for lid in FAKE_LINES:
        blend_line(lid)
    print("Done.")


if __name__ == "__main__":
    main()
