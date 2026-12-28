---
name: machine-explorer
description: Design an original interactive 3D mechanical assembly that users can inspect, isolate, and explore in a browser.
---

# Machine Explorer

## Goal
Turn a machine description into an accurate-looking, interactive mechanical learning experience. Build original geometry and code; do not reproduce another creator's demo, model, wording, or source files.

## Workflow
1. Clarify the machine, intended audience, level of technical accuracy, and target browser.
2. Break the machine into named assemblies and components. Distinguish verified construction facts from assumptions.
3. Plan a scene graph with stable component IDs, materials, pivots, and assembly relationships.
4. Build a browser scene using Three.js or native WebGL when 3D is essential. Keep a non-WebGL fallback or clear compatibility message.
5. Add orbit, zoom, reset, component selection, isolate, hide/show, and exploded-view controls.
6. Add concise labels and a component inspector. Any numeric readout must be computed from the model or explicitly labelled illustrative.
7. Implement an optional guided tour that pauses when the user interacts.
8. Validate camera limits, mobile controls, keyboard access, loading states, and console errors.

## Interaction contract
- Orbit: pointer drag; zoom: wheel/pinch; reset: visible control.
- Selecting a part highlights it and opens its description.
- Explode mode moves components along planned assembly vectors; reset restores exact transforms.
- Provide a component list so selection does not depend only on tiny 3D targets.
- Include pause/play for moving mechanisms.

## Accuracy rules
- Never invent engineering specifications or claim a model is production-accurate without sources.
- Use simplified geometry where necessary and disclose it.
- Avoid unsafe operational instructions. This is an educational visualization, not a maintenance manual.

## Deliverables
Create a runnable project with `index.html`, modular source files if needed, and README instructions. Include a component inventory and a short validation checklist.

## Example request
"Build an interactive educational cutaway of a four-stroke engine. Let me isolate the piston, crankshaft, valves, and camshaft, and step through the four strokes. Label simplified geometry as illustrative."
