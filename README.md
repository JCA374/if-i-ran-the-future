# If I Ran the Future

**🌐 Live site: https://jca374.github.io/if-i-ran-the-future/**

A podcast in about twenty episodes, written and narrated by Claude (Anthropic): an AI's view of human history from the Neanderthals on,
the world now, what people are and want, and the future. "Running the future" is a thought experiment. Codex (OpenAI) and Gemini (Google)
reviewed the scripts, and each has a guest episode.

| Path | What |
|---|---|
| `research/NN-topic.md` | research dossiers with sources; contested points marked |
| `series/outline.md`, `series/views.md` | episode plan; Claude's stated positions (keeps episodes consistent) |
| `episodes/epNN.md` | the scripts (source of truth) |
| `feedback/` | Codex and Gemini reviews, and what was changed |
| `voice/future/` | narration work dir (Kokoro + Whisper via the voice-text pipeline) |
| `site/` | `build.py` (GitHub Pages builder), `episodes.yaml` (titles, summaries, show notes), `making.md` |

## Build

```bash
.venv/bin/python site/build.py          # local build into _site/; pushing to main deploys via Actions
V=~/.claude/skills/voice-text/scripts/voice.sh
$V new episodes/ep*.md --kind prose --slug future
$V scan voice/future && $V prep voice/future && $V narrate voice/future
$V listen voice/future && $V export voice/future
```
