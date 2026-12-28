---
name: isometric-explainer
description: Create an original isometric visual explanation of a concept, system, or process with interactive labels and readouts.
---

# Isometric Explainer

## Goal
Explain a topic through a carefully composed isometric scene made from original SVG, CSS, canvas, or 3D geometry.

## Workflow
1. Identify the concept, audience, learning objective, and key components.
2. Write a factual outline before drawing. Separate established facts from illustrative analogies.
3. Choose a consistent isometric projection, scale, palette, lighting direction, and label system.
4. Construct components as reusable SVG groups or scene objects with meaningful IDs.
5. Add progressive reveal, hover/focus labels, optional assembly separation, and a compact live readout where appropriate.
6. Make the scene legible at laptop and mobile widths.
7. Check labels, keyboard navigation, reduced-motion behavior, and factual consistency.

## Visual system
- Use a coherent 30-degree isometric grid unless the subject requires another projection.
- Establish a restrained palette with sufficient contrast.
- Use depth, shadows, and layering consistently; avoid decorative effects that reduce clarity.
- Keep labels attached to the relevant component and provide a list-based alternative.

## Readout rules
A readout must be driven by explicit model state or sourced values. Do not fabricate live measurements. If values are illustrative, label them clearly.

## Deliverables
Provide a self-contained browser page, source assets, a short explanation of the visual metaphor, and a validation checklist.

## Example request
"Explain how a token-bucket rate limiter works as an isometric system. Animate tokens entering, accumulating, and being consumed, with adjustable arrival rate and bucket capacity."
