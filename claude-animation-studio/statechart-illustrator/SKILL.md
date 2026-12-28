---
name: statechart-illustrator
description: Create an approachable illustrated chart or process graphic whose controls follow a real state model.
---

# Statechart Illustrator

## Goal
Build clear, playful 2D visuals for a process, schedule, or decision system. The appearance may be hand-drawn-inspired, but the underlying behavior must be deterministic and testable.

## Workflow
1. Identify states, events, guards, actions, transitions, and terminal conditions.
2. Define the state machine in plain language and a structured data object before drawing.
3. Select the best chart form: timeline, state diagram, flow map, sequence, or comparison.
4. Render original vector or canvas artwork with a consistent line weight and typography.
5. Wire every button and interactive element to a valid transition or parameter change.
6. Show current state, available actions, and a concise explanation of why a transition is or is not allowed.
7. Test all transitions, invalid actions, reset behavior, and keyboard operation.

## Rules
- Do not draw controls that appear interactive but do nothing.
- Keep rendering separate from state-transition logic.
- Include a text/table alternative for complex visuals.
- Use illustrative styling without imitating a named artist or proprietary chart product.

## Deliverables
A browser-ready visual, state definition, interaction notes, and test cases.

## Example request
"Illustrate a bakery's morning workflow as an interactive statechart. Let users advance through preparation, baking, cooling, and dispatch, and prevent dispatch before quality check."
