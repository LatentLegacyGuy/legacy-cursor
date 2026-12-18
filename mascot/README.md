# Mascot

The mascot is a small, block-shaped, four-legged orange creature — inspired by Anthropic's blocky visual language in agent-demo and merchandise contexts. It runs across the terminal screen as text is written.

Status: **placeholder — not yet drawn.**

## Target assets

- `block-creature.svg` — vector master
- `block-creature-16x16.png` — favicon / small icon
- `block-creature-64x64.png` — repo header / social preview
- `animation-frames/` — running cycle frames (left-to-right)
  - `frame-01.svg` — pose: leg forward
  - `frame-02.svg` — pose: mid-stride
  - `frame-03.svg` — pose: leg back
  - `frame-04.svg` — pose: mid-stride (opposite)
- `animation-frames/idle/`
  - `blink.svg` — brief closed-eye frame
  - `rest.svg` — sitting at prompt, no motion

## Color palette

Base orange: `#CC785C` (Anthropic burnt-orange)
Shadow: `#8E4E35`
Highlight: `#E8A188`
Background-transparent: alpha channel

Hex deliberately chosen to match the broader AI-model-preservation visual world; feel free to propose alternatives.

## Style constraints

- Pixel-block aesthetic (reads cleanly at 16px as well as 64px)
- Clearly four-legged (not bipedal, not amorphous)
- Face/front end slightly rounded or tapered to give a sense of direction
- No eyes with pupils — simple dark squares suffice
- Readable silhouette against both light and dark terminal backgrounds

## ASCII fallback

For terminals that cannot render inline images, an ASCII version:

```
 ▄▄▄▄
▐    ▌
▐ ▀▀ ▌
 ▀▌ ▐▀
```

(placeholder — improve welcome)

## Note

This is a fan-made artifact. It is not an official Anthropic asset and makes no claim to the Anthropic trademark or visual identity.
