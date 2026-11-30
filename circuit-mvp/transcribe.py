"""Transcribe brooch recordings into a dated journal.

Setup (laptop or Raspberry Pi 5):
    pip install faster-whisper
Use:
    python transcribe.py /path/to/sd-card
Writes journal.md next to the WAV files. Already-done files are skipped.
"""
import sys, os, datetime
from pathlib import Path
from faster_whisper import WhisperModel

folder = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
journal = folder / "journal.md"
done = journal.read_text() if journal.exists() else ""

model = WhisperModel("base.en", device="cpu", compute_type="int8")

for wav in sorted(folder.glob("*.wav")):
    if wav.name in done:
        continue
    segments, _ = model.transcribe(str(wav))
    text = " ".join(s.text.strip() for s in segments).strip() or "(no speech)"
    when = wav.stem if not wav.stem.startswith("entry_") else \
        datetime.datetime.fromtimestamp(os.path.getmtime(wav)).strftime("%Y-%m-%d %H:%M")
    entry = f"## {when}  ({wav.name})\n\n{text}\n\n"
    with open(journal, "a") as f:
        f.write(entry)
    print(entry)
