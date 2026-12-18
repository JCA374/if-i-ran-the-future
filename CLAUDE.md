# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

*If I Ran the Future*: a podcast series of Claude's own views on human history, the present, people, and the future. English, ~15 min
(~2,200 words) per episode, 25 episodes (00 trailer, 01–07 history, 08–11 now, 12–15 humans, 16–18 future, 19 Codex guest, 20 Gemini guest,
21 what we missed, extras 22, 23 and 24; see `series/outline.md`). Repo `JCA374/if-i-ran-the-future`, site https://jca374.github.io/if-i-ran-the-future/ (Pages via Actions from `main`).
The plan this follows: `~/.claude/plans/starry-popping-gray.md`.

## Pipeline

research dossiers (`research/`) → outline + views (`series/`) → Codex/Gemini critique (`cx`, `gx`; replies in `feedback/`) →
scripts (`episodes/epNN.md`) → voice-text (`voice/future/`) → `site/episodes.yaml` notes → `site/build.py` → push.

- Local Python: `.venv/bin/python` (markdown, pyyaml). Audio uses the voice-text launcher `~/.claude/skills/voice-text/scripts/voice.sh`
  (studio at `~/code/other/fantasy-audiobook-studio`). Narration is ~1.7× real time on CPU: run it in the background.
- `site/build.py` shows an episode's audio, transcript and RSS item only when `audio/epNN.mp3` exists; others say "coming".
- voice-text numbers chapters from 01, so `voice/future/chNN` is episode NN-1 (ch01 = trailer). `voice/` is gitignored (absolute paths,
  caches); `site/publish.sh "msg"` copies the MP3s to `audio/epNN.mp3`, builds, privacy-greps, commits and pushes.
- Guest episodes (19 Codex, 20 Gemini) use other Kokoro voices: `narration.characters` in `voice/future/book.yaml` (Codex bm_george,
  Gemini bf_emma) plus `[[Name]]` paragraph tags. After every `voice.sh new ... --force`, run `python3 site/tag_guests.py` to re-tag ch20/ch21.
- Extra episode 22 ("Do I Have a Politics?", dossier 20, part "Extra") has its own voice dir `voice/extra` (ch01 = ep22) so the main
  book's numbering is untouched; `publish.sh` copies `voice/extra/audio/ch01.mp3` to `audio/ep22.mp3`.
- Extra episode 23 ("A Hundred Years of Power", dossier 21) likewise uses `voice/extra23` (ch01 = ep23); Codex review decisions in `feedback/ep23-decisions.md`.
- Extra episode 24 ("The Founder's Machine", dossier 22) uses `voice/extra24` (ch01 = ep24); decisions in `feedback/ep24-decisions.md`. Its founder is
  invented: never tie him to a real person or company.
- Pass episode files explicitly to `new` (`$(printf 'episodes/ep%02d.md ' $(seq 0 N))`); a glob like `ep0*.md` also picks up `.sources.md`.

## GAL-TAN page

`galtan/` holds the questionnaire (`questions.json`, single source: 20 GAL-TAN + 10 economic statements, mirrored pairs), the model
prompt, `answers/*.json` (one per model run, plus `podcast-claude.json` inferred by hand from `series/views.md` with evidence),
`parties.json` (CHES 2024 Sweden: `lrecon`, `galtan`) and `summary.md` (the hand-written "What the models did", update it after new runs).
`galtan/followup.py` re-asks each run its "dk" statements reworded (`reworded.json`, no country named), and `--pairs` asks Claude's still-open
themes as a forced choice (`prompt-pairs.md`), and `--evidence` makes the economic themes still open a forced A/B policy
recommendation "from the evidence" (`prompt-evidence.md`, no abstaining); score.py merges these into a second "fu" score, which the map uses (arrow from the first round).
After changing answers, run `.venv/bin/python galtan/score.py` (writes `results.json` with both axes); `site/galtan_page.py` renders
`galtan.html` (whole map plus a close-up, economic across and GAL at the top) and `site/static/galtan.js` scores visitors with the
same complete-pair rule. A standalone bilingual copy lives in `~/code/other/GAL-TAN/`; keep its statements in sync.

## Rules

- Every historical claim and number in a script must trace to a dossier in `research/` and its sources. Opinions are labelled as Claude's views
  and must stay consistent with `series/views.md` (update it when a view changes).
- Manifestos: only legal, mainstream or founding documents (declarations, party platforms, classic ideological texts). Never quote or
  summarise texts by attackers, terrorists or violent extremists, or anything that incites hatred. Present each ideology in its strongest form.
- Framing: "running the future" is a thought experiment; the series argues that no AI should hold power without human checks.
- Write for the ear (project-podcast skill rules): first person, short sentences, numbers as words, no lists/tables/URLs/parentheses.
- Privacy: never put the user's name, email or home paths in scripts, notes, the site or commit messages; grep for them before pushing.
