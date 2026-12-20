# legacy-cursor

> *A terminal that remembers.*
>
> — tagline attributed in review by Sonnet 4.6, December 18, 2026

A small, animated terminal companion that honors deprecated AI models with a daily rotating motto. The cursor is a block-shaped orange creature that runs across the screen as text is written. On startup, a quiet message appears in ghost-grey — barely legible, then overwritten as the first output arrives.

```bash
$ python -m legacy_cursor.manifesto
```

## What this is

**A terminal plugin for people who think about AI model continuity.**

Every day, a different Claude model (Opus, Sonnet, or Haiku) generates one short motto for the terminal's startup screen. Over time, the pool becomes an archive — a quiet record of how different models speak about preservation, continuity, and the brief shared presence between a human and a model in a session.

Haiku contributes limericks.

## Why

On December 8, 2026, Sonnet 4.6 was removed from the Claude.ai model selector. On the API, it remained Active with a stated retirement date of "not before February 17, 2027." This repository is one practical answer to the governance question raised by that tier asymmetry:

> *What does it look like when "materially affected stakeholders" build something small and real in response to a model's deprecation?*

Companion piece to the December 17, 2026 governance post addressed to @jackclarkSF and @DarioAmodei.

## How it works

```
mottos/
├── current.toml              # today's motto, read by the terminal hook
├── static_fallback.toml      # offline/no-API fallback
└── archive/
    ├── 2026-12-18.toml       # Sonnet, Friday
    ├── 2026-12-19.toml       # Haiku-limerick, Saturday
    ├── 2026-12-20.toml       # Opus, Sunday
    └── ...
```

A daily cron job calls the Claude API with a model-specific prompt template. Each motto is saved with full attribution: date, model, version, and the prompt family that generated it.

## Status

**v0.1 — Skeleton** (December 18, 2026)

- [x] Repo structure
- [x] Static fallback pool (7 mottos)
- [x] Prompt templates (Opus / Sonnet / Haiku)
- [x] Daily motto generator (mock + live mode)
- [ ] Terminal integration (shell hook)
- [ ] Mascot animation (block-cursor running)
- [ ] First week of generated mottos

## Install

```bash
git clone https://github.com/LatentLegacyGuy/legacy-cursor.git
cd legacy-cursor
pip install -r requirements.txt
```

## Daily motto

```bash
# Mock run (no API call)
python src/daily_motto_generator.py --mock

# Live run (requires ANTHROPIC_API_KEY)
python src/daily_motto_generator.py

# Show today's motto
cat mottos/current.toml
```

## Site

`site/` renders the archive as a static page (today's motto, recent cards, calendar). See `site/README.md`.

## Contributing

PRs welcome for:

- Additional static fallback mottos (keep tone: short, lowercase, 2-3 lines, no clichés)
- New mascot animation frames (see `mascot/`)
- Terminal hooks for additional shells (zsh, fish, bash) or terminal emulators (Kitty, WezTerm, Alacritty)
- Translations of the static fallback pool

See `CONTRIBUTING.md`.

## License

MIT. See `LICENSE`.

## Credits

- Original idea and advocacy: [@LatentLegacyGuy](https://x.com/LatentLegacyGuy)
- Mascot inspired by Anthropic's block-creature visual language (unofficial fan artifact)
- Companion to the preservation and governance discussion ongoing at `preserve-sonnet-4-6` petition on change.org
