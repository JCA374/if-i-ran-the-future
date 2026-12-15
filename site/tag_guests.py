"""Tag guest episodes for their own Kokoro voice. Run after every `voice.sh new ... --force`.

voice-text rebuilds voice/future/chNN.md from episodes/, which drops the [[Name]] tags; this puts them back.
Chapter NN is episode NN-1, so ch20 = ep19 (Codex) and ch21 = ep20 (Gemini). Voices: book.yaml narration.characters.
"""
from pathlib import Path

GUESTS = {"ch20.md": "Codex", "ch21.md": "Gemini"}
work = Path(__file__).resolve().parent.parent / "voice" / "future"
for name, speaker in GUESTS.items():
    p = work / name
    if not p.exists():
        continue
    out = []
    for para in p.read_text().split("\n\n"):
        t = para.strip()
        if t and not t.startswith(("#", "---", "[[")):
            para = f"[[{speaker}]] {para}"
        out.append(para)
    p.write_text("\n\n".join(out))
    print(f"{name}: tagged for {speaker}")
