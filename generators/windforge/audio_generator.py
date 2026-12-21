"""Deterministic original SFX synthesis for Windforge Expedition.

Pure Python standard library; no external samples, APIs or copyrighted audio.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import wave
from pathlib import Path

RATE = 48000


class Noise:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0x7FFFFFFF

    def next(self) -> float:
        self.state = (self.state * 1103515245 + 12345) & 0x7FFFFFFF
        return (self.state / 0x7FFFFFFF) * 2.0 - 1.0


def write_wave(path: Path, samples: list[float]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        frames = bytearray()
        for sample in samples:
            clamped = max(-1.0, min(1.0, sample))
            frames.extend(struct.pack("<h", int(round(clamped * 32767.0))))
        out.writeframes(bytes(frames))


def envelope(t: float, total: float, attack: float = 0.015, release: float = 0.12) -> float:
    if t < attack:
        return t / max(attack, 1e-6)
    if t > total - release:
        return max(0.0, (total - t) / max(release, 1e-6))
    return 1.0


def tone(name: str) -> tuple[list[float], float]:
    if name == "attack":
        duration = 0.20
        n = Noise(101)
        return [
            envelope(i / RATE, duration, 0.005, 0.12)
            * (0.5 * math.sin(2 * math.pi * (620 - 1400 * i / RATE) * i / RATE) + 0.25 * n.next())
            for i in range(int(RATE * duration))
        ], duration
    if name == "hit":
        duration = 0.17
        n = Noise(202)
        return [
            envelope(i / RATE, duration, 0.002, 0.13)
            * (0.38 * math.sin(2 * math.pi * 140 * i / RATE) + 0.42 * n.next())
            for i in range(int(RATE * duration))
        ], duration
    if name == "hurt":
        duration = 0.28
        n = Noise(303)
        return [
            envelope(i / RATE, duration, 0.004, 0.18)
            * (0.42 * math.sin(2 * math.pi * 92 * i / RATE) + 0.18 * n.next())
            for i in range(int(RATE * duration))
        ], duration
    if name == "upgrade":
        duration = 0.78
        freqs = [392.0, 493.88, 587.33, 783.99]
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            step = min(len(freqs) - 1, int(t / (duration / len(freqs))))
            f = freqs[step]
            samples.append(envelope(t, duration, 0.01, 0.2) * 0.36 * math.sin(2 * math.pi * f * t))
        return samples, duration
    if name == "victory":
        duration = 1.35
        chord = [261.63, 329.63, 392.0, 523.25]
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            value = sum(math.sin(2 * math.pi * f * t + idx * 0.2) for idx, f in enumerate(chord)) / len(chord)
            samples.append(envelope(t, duration, 0.02, 0.55) * 0.5 * value)
        return samples, duration
    if name == "pickup":
        duration = 0.24
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            f = 660.0 + 440.0 * (t / duration)
            samples.append(envelope(t, duration, 0.004, 0.15) * 0.30 * math.sin(2 * math.pi * f * t))
        return samples, duration
    if name == "gate_open":
        duration = 0.72
        n = Noise(505)
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            f = 180.0 - 80.0 * (t / duration)
            saw = 2.0 * ((t * f) % 1.0) - 1.0
            samples.append(envelope(t, duration, 0.006, 0.30) * (0.20 * saw + 0.10 * n.next()))
        return samples, duration
    if name == "boss_horn":
        duration = 1.25
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            base = 98.0 if t < duration * 0.62 else 110.0
            v = 0.34 * math.sin(2 * math.pi * base * t) + 0.18 * math.sin(2 * math.pi * base * 2.01 * t)
            samples.append(envelope(t, duration, 0.03, 0.45) * v)
        return samples, duration
    if name == "combat_drone":
        duration = 3.2
        n = Noise(606)
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            pulse = 0.58 + 0.28 * math.sin(2 * math.pi * 1.25 * t)
            v = 0.16 * math.sin(2 * math.pi * 82.4 * t) + 0.08 * math.sin(2 * math.pi * 123.5 * t)
            samples.append(envelope(t, duration, 0.10, 0.18) * pulse * (v + 0.025 * n.next()))
        return samples, duration
    if name == "forge_wind":
        duration = 4.0
        n = Noise(404)
        state = 0.0
        samples = []
        for i in range(int(RATE * duration)):
            t = i / RATE
            state = state * 0.985 + n.next() * 0.015
            swell = 0.55 + 0.25 * math.sin(2 * math.pi * 0.25 * t)
            edge = 1.0
            if t < 0.08:
                edge = t / 0.08
            elif t > duration - 0.08:
                edge = (duration - t) / 0.08
            samples.append(max(-1.0, min(1.0, state * 3.2 * swell * edge)))
        return samples, duration
    raise ValueError(name)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    rows = []
    for name in ["attack", "hit", "hurt", "upgrade", "victory", "forge_wind", "pickup", "gate_open", "boss_horn", "combat_drone"]:
        samples, duration = tone(name)
        path = out / f"{name}.wav"
        write_wave(path, samples)
        rows.append(
            {
                "name": name,
                "path": path.name,
                "bytes": path.stat().st_size,
                "duration_seconds": round(duration, 4),
                "sample_rate": RATE,
                "channels": 1,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
        )
    print(json.dumps({"generator": "windforge-audio-v1", "original": True, "files": rows}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
