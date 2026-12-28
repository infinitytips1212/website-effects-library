---
name: diagram-motion
description: Produce interactive animated diagrams, system maps, and exploded views with export-friendly browser output.
---

# Diagram Motion

## Goal
Convert a written specification into a visual system map that can be explored step by step and exported from the browser.

## Supported forms
Architecture maps, flowcharts, sequence diagrams, data flows, lifecycle diagrams, layered stacks, and exploded object views.

## Workflow
1. Extract entities, relationships, directionality, hierarchy, and sequence from the specification.
2. Confirm ambiguous relationships instead of silently inventing them.
3. Choose SVG for precise labelled diagrams; use canvas or WebGL only when justified.
4. Create a layout with readable spacing, consistent connectors, and a clear visual hierarchy.
5. Animate one meaningful step at a time. Provide play, pause, step forward, step back, and reset.
6. Add hover/focus details and a text description of each step.
7. Make the page export-friendly: responsive SVG, print styles, and a clear export path where feasible.
8. Verify that animation does not obscure labels and that reduced-motion preferences are respected.

## Export guidance
Prefer standards-based SVG and browser print. If PNG or video export is requested, implement it with available browser APIs or documented optional tooling; never claim an export format works until tested.

## Deliverables
Runnable page, editable diagram data, step descriptions, and validation checklist.

## Example request
"Create an animated exploded view of a web application stack: interface, application logic, API layer, database, queue, and monitoring. Let me reveal each layer and inspect its responsibilities."
