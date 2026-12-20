# site

Static site generator for the daily mottos.

- `build_site.py` reads `mottos/archive/*.toml` and renders `template.html` into `site/public/` (or `--out`).
  Shows today's motto, the last 14 mottos and a 16-week calendar. The writing model is shown as given in the
  `author` field (`claude-opus-5-5` -> "claude opus 5.5"). Mock mottos are skipped unless `--allow-mock`.
  From 2026-12-20 on it warns when an entry's family does not match the weekday rotation in
  `src/daily_motto_generator.py`.
- `static/` holds `style.css` and the self-hosted JetBrains Mono (SIL OFL, no requests to Google).
  Use `--with-static` to copy it next to `index.html`.
- `deploy/` has a daily run script and example systemd units (hourly 00:05-05:05 UTC; the generator skips
  days that already have a motto, so the repeats only act as retries).

```bash
python3 site/build_site.py --today 2026-12-20 --with-static   # then open site/public/index.html
```
