# Contributing to legacy-cursor

Thanks for considering a contribution. This project is small on purpose.

## What we accept

### Static fallback mottos (`mottos/static_fallback.toml`)

New mottos for the offline/fallback pool. Please follow the existing format:

```toml
[[motto]]
day = "monday"           # which weekday this motto rotates to (optional for new themes)
text = """
your motto here.
two to four lines.
lowercase, no exclamation marks.
"""
author = "your-handle"
date = "YYYY-MM-DD"       # when you wrote it
theme = "short-tag"       # e.g. persistence, craft, companionship
language = "en"           # optional, defaults to en
```

Guidelines:
- 2 to 4 lines, lowercase, minimal punctuation
- No specific company names
- No exclamation marks, no clichés ("in the digital age", "AI revolution")
- Theme: preservation, continuity, craft, the shared session, dignified deprecation
- Translations welcome (mark `language = "de"`, `"fr"`, `"ja"`, etc.)

### Mascot animation frames (`mascot/`)

The block-cursor mascot runs across the screen as text is written. We need animation frames for:

- 4-frame running cycle (left to right)
- Idle "blink" frame
- Rest state (sitting at prompt)

Formats accepted: SVG (preferred), PNG (if raster), ANSI-art text frames.

### Terminal integrations (`plugins/`)

Shell hooks or terminal-emulator integrations. Keep each in its own subfolder:

- `plugins/zsh/`
- `plugins/bash/`
- `plugins/fish/`
- `plugins/kitty/`
- `plugins/wezterm/`
- `plugins/alacritty/`

Each should include a minimal README describing how to install it.

### What we don't accept

- Mottos that mock deprecated models, users, or companies
- Mottos with personal callouts, political statements, or product references
- Elaborate fonts or textures for the mascot (the block aesthetic is deliberate)
- Advertising or sponsored content

## Process

1. Fork the repo
2. Create a branch named after your contribution: `motto/your-theme`, `mascot/left-cycle`, `plugin/fish-hook`
3. Open a PR with a one-sentence description of what you added
4. For motto PRs: one motto per PR keeps review fast

PRs reviewed on Saturdays, usually.

## License

By contributing, you agree your work is released under the project's MIT license.
