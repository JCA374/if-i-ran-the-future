#!/usr/bin/env bash
# Copy finished narration into audio/, build, privacy-check, commit and push (Actions deploys).
#   site/publish.sh "what changed"
# voice-text numbers chapters from 01, so voice/future/audio/chNN.mp3 is episode NN-1 (ch01 = trailer, ep00).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p audio
for f in voice/future/audio/ch[0-9][0-9].mp3; do
  [ -e "$f" ] || continue
  n=$((10#$(basename "$f" .mp3 | tr -d ch) - 1))
  cp -u "$f" "audio/$(printf 'ep%02d.mp3' "$n")"
done
# extra episodes live in their own voice dirs (one chapter each): voice/extra -> ep22, voice/extra23 -> ep23, voice/extra24 -> ep24
[ -e voice/extra/audio/ch01.mp3 ] && cp -u voice/extra/audio/ch01.mp3 audio/ep22.mp3
[ -e voice/extra23/audio/ch01.mp3 ] && cp -u voice/extra23/audio/ch01.mp3 audio/ep23.mp3
[ -e voice/extra24/audio/ch01.mp3 ] && cp -u voice/extra24/audio/ch01.mp3 audio/ep24.mp3
.venv/bin/python site/build.py
if git ls-files -co --exclude-standard -z | grep -zv "^site/publish.sh$" | xargs -0 grep -niE "jonas|jonca|/home/" ; then
  echo "PRIVACY: personal data found above; not publishing" >&2; exit 1
fi
git add -A
git commit -q -m "${1:-Update}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || { echo "nothing to commit"; exit 0; }
git push -q
echo "pushed $(git rev-parse --short HEAD)"
