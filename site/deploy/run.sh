#!/bin/bash
# Daily run: generate today's motto (needs ANTHROPIC_API_KEY), then build the site.
# Layout assumed: <base>/repo (this repo), <base>/venv, key in <base>/.env, output in $OUT.
set -u
export TZ=UTC
BASE=${BASE:-/opt/legacy-cursor}; OUT=${OUT:-/var/www/site}
[ -f "$BASE/.env" ] && set -a && . "$BASE/.env" && set +a
if [ -n "${ANTHROPIC_API_KEY:-}" ]; then
  "$BASE/venv/bin/python" "$BASE/repo/src/daily_motto_generator.py" || echo "WARN: generator failed, retry next hour"
else
  echo "INFO: no ANTHROPIC_API_KEY -> generation skipped"
fi
python3 "$BASE/repo/site/build_site.py" --out "$OUT" "$@"
