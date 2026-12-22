---
name: infinity-hero-effects
description: "Creates layered, animated landing-page hero experiences with grain gradients, refractive prism panels, depth-map parallax, background typography, 3D paper bends, brush reveals, procedural clouds and volumetric light rays."
compatibility: "Modern browsers with Canvas 2D; WebGL is optional. Node 20+ recommended for local development."
---

# Infinity Hero Effects

Build a polished hero section that begins as a complete, readable page and progressively gains visual depth. This is an independent implementation of a comparable effect set; the runtime and documentation in this folder are original.

## Included effects

1. **Grain gradient** — a brand-coloured atmospheric backdrop with restrained film grain.
2. **Prism glass** — a translucent ribbed panel that refracts the live scene beneath it.
3. **Depth parallax** — foreground and background layers respond to pointer movement; touch devices use slow autonomous motion.
4. **Background typography** — large brand words or inscriptions sit behind the foreground subject.
5. **3D paper bend** — a flat sheet appears to roll away at its edges.
6. **Brush reveal** — a textured stroke is revealed progressively along a supplied path.
7. **Procedural clouds** — soft cloud forms drift across open sky.
8. **Volumetric rays** — visible shafts of light spread from a plausible source.

## Quick start

Copy `kit/` into your web project. Open `demo/index.html` through a local server (not file://):

```bash
cd infinity-hero-effects
python3 -m http.server 8080
```

Visit `http://localhost:8080/demo/`.

## Build workflow

### 1. Read the hero before choosing effects
Record the subject, backdrop, visible light source, available negative space and brand materials. Effects should solve a visual need rather than decorate an already complete photograph.

### 2. Choose and order effects
Choose up to three primary effects for one hero. Use the smallest visual change first and the most substantial last. Typical combinations:

- Portrait + studio wall: grain gradient → background typography → depth parallax.
- Landscape + open sky: clouds → depth parallax → volumetric rays.
- Editorial poster or paper-led page: background typography → paper bend → brush reveal.
- Glass-related brand: prism glass can be used as a restrained supporting effect.

Do not place a texture over important facial detail or headline text. Keep the interface stationary while the image layers move.

### 3. Prepare assets
- Use photographs you own or have permission to use.
- For parallax, supply a depth map matching the photograph's dimensions. White represents near; black represents far. A subject cut-out can be placed on its own transparent PNG layer.
- For brush reveal, supply a transparent PNG of real brushwork. Do not use a brush font as a substitute for a painted mark.
- Keep the subject and depth map aligned. Inspect edges at mobile width before publishing.

### 4. Add the runtime
Import the runtime from `kit/infinity-hero.js`. Effects follow a common contract:

```js
{ name: 'Effect name', duration: 0.9, easing: 'smooth', apply(progress) { /* 0 to 1 */ } }
```

`createEffectSequence()` applies each effect cumulatively. Call `play()` after images and fonts are ready. The sequence respects `prefers-reduced-motion`.

### 5. Check the result
Test at 390 px wide and desktop width. Check:
- The initial page is already useful and readable.
- Each effect is immediately recognisable.
- Earlier effects remain visible after later steps.
- The subject stays inside the crop during parallax.
- Headline, navigation and calls to action remain stationary.
- Reduced-motion mode shows the final state without animated movement.

## Effect API

See `kit/effects.js` for the eight effect builders and `kit/infinity-hero.js` for sequencing, easing, pointer following and reduced-motion handling. The demo shows how to compose them.

## Licensing and provenance

The code in this folder is an independent implementation written for Infinity Hero Effects. It is not a renamed or stripped copy of another author's source. The visual feature categories are common web-design techniques. Third-party libraries, fonts, photographs and models are not bundled; obtain and follow their licences separately.