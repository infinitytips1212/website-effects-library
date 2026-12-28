---
name: physics-showcase
description: Build an original browser-based mechanical demonstration with interactive motion, cutaways, and clearly stated physics assumptions.
---

# Physics Showcase

## Goal
Create a visually rich but technically honest machine demonstration. This skill prioritises transparent assumptions and educational interaction over unsupported claims of photorealism or engineering accuracy.

## Workflow
1. Identify the machine, motion to demonstrate, intended audience, and required fidelity.
2. Decide whether a kinematic model is sufficient or whether a physics engine is justified.
3. Document coordinate system, units, constraints, forces, and simplifying assumptions.
4. Build original geometry and a deterministic simulation loop.
5. Add camera controls, section/cutaway mode, component isolation, motion controls, and reset.
6. Where useful, show force, speed, torque, or energy values derived from the model and display their units.
7. Validate stable behavior, pause/resume, parameter bounds, and performance.

## Physics integrity
- Do not claim real-world fidelity unless the model has been validated against suitable reference data.
- Distinguish illustrative parameters from sourced specifications.
- Avoid false precision; round values to match model quality.
- Do not provide operational guidance for hazardous machinery.

## Deliverables
A runnable browser demo, source code, assumptions and equations, interaction guide, and test checklist.

## Example request
"Build an educational cutaway of a small turbine. Show the main flow path and animate the rotor at an adjustable illustrative speed. Explain which parts are simplified."
