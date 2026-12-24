"""Transcribe a lesson recording with faster-whisper on CPU.

Usage:
    ffmpeg -i lesson.mp4 -ac 1 -ar 16000 lesson.wav
    python transcribe.py lesson.wav --language ru --out transcript.txt [--offset 3600] [--model small]

The input must be a 16 kHz mono WAV. Output lines look like "[01:02:03] text".
If a run is cut off, start again with --offset <seconds>; lines are appended.
"""

import argparse
import wave

import numpy as np
from faster_whisper import WhisperModel


def stamp(seconds):
    s = int(seconds)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("wav")
    parser.add_argument("--language", default=None, help="teacher's language, e.g. ru, en, az")
    parser.add_argument("--out", default="transcript.txt")
    parser.add_argument("--offset", type=float, default=0.0, help="start at this many seconds")
    parser.add_argument("--model", default="small")
    args = parser.parse_args()

    with wave.open(args.wav, "rb") as w:
        if w.getframerate() != 16000 or w.getnchannels() != 1:
            raise SystemExit("Convert first: ffmpeg -i in.mp4 -ac 1 -ar 16000 out.wav")
        w.setpos(int(args.offset * 16000))
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    audio = audio.astype(np.float32) / 32768.0

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(audio, language=args.language, vad_filter=True)

    with open(args.out, "a", encoding="utf-8") as out:
        for seg in segments:
            line = f"[{stamp(seg.start + args.offset)}] {seg.text.strip()}"
            print(line, flush=True)
            out.write(line + "\n")
            out.flush()


if __name__ == "__main__":
    main()
