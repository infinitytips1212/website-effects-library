# Infinity Hero Effects

An original, lightweight toolkit for cinematic landing-page hero effects.

## Features
- Grainy brand gradients
- Refractive prism panel
- Depth-map / layered parallax
- Background typography reveal
- 3D paper-edge bend
- Brush-stroke reveal
- Procedural cloud layer
- Volumetric light rays
- Sequential effect playback
- Reduced-motion support

## Run the demo
From this folder:

```bash
python3 -m http.server 8080
```

Open http://localhost:8080/demo/.

## Structure
- `SKILL.md` — instructions for using the skill
- `kit/infinity-hero.js` — sequence controller, easing and pointer follower
- `kit/effects.js` — independent effect implementations
- `kit/infinity-hero.css` — layout and accessibility defaults
- `demo/` — runnable example

All code in this folder is independently written for this repository.