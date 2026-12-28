# Infinity Tips — Claude Animation Studio

Seven independently authored Claude Code skills for building interactive browser-based visuals. These are original workflows and implementation specifications, not copies or ports of third-party repositories.

## Skills

| Skill | Purpose |
|---|---|
| `machine-explorer` | Interactive, explorable mechanical assemblies |
| `isometric-explainer` | Isometric educational objects and process explainers |
| `factory-simulator` | Animated production lines with computed throughput |
| `statechart-illustrator` | Hand-drawn-style charts and interactive state machines |
| `diagram-motion` | Animated system diagrams and exploded views |
| `science-figure-lab` | Evidence-linked scientific and educational figures |
| `physics-showcase` | Browser-based machine demonstrations with transparent physics assumptions |

## Installation

Copy the desired skill folder into your project's `.claude/skills/` directory, or install this repository as a local skill source using the workflow supported by your Claude Code version.

Example:
```bash
mkdir -p .claude/skills
cp -R claude-animation-studio/machine-explorer .claude/skills/
```

Restart or reload Claude Code skills if needed, then invoke the skill by name or describe the task.

## Requirements

- Claude Code with filesystem and terminal access.
- Node.js 20+ recommended for browser tooling.
- A modern browser with WebGL2 for 3D scenes.
- Optional: Playwright for browser validation and screenshots.

Each skill defines its own dependency requirements. Do not install dependencies unless the generated project needs them.

## Working principles

- Generate original code and assets for each project.
- Prefer a self-contained HTML/CSS/JavaScript deliverable when practical.
- Use real calculations for interactive readouts; never present decorative values as measured data.
- Label assumptions, approximations, and simulated behavior.
- Validate controls, responsive layout, and browser-console errors.
- Do not copy third-party code, artwork, prompts, documentation, or proprietary templates.
- Check dependency and asset licences before adding them to a project.

## Typical output

A project folder containing an `index.html`, local CSS/JS modules where appropriate, a short README, and a validation checklist.

## Licence

Original skill instructions in this directory are provided under the MIT License. This licence does not apply to third-party dependencies or assets that a generated project may use.
