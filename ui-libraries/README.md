# UI Libraries Directory

A curated directory of ten third-party UI libraries for building polished websites and applications. This directory is an index and integration guide; it does not redistribute their source code, paid assets, or components.

> **Licence reminder:** Each project has its own terms. Check the current licence and pricing before installing or using components, especially in commercial/client projects. A free download does not automatically mean commercial use is permitted.

## Libraries

| # | Library | Best for | Official site | Source / docs |
|---|---|---|---|---|
| 1 | affectUI | AI product interfaces, agent screens, approval cards, inboxes and motion effects | [affectUI](https://affectui.com/) | [Website](https://affectui.com/) |
| 2 | HorizonX | Animated backgrounds, shaders, editable textures, 3D mockups and UI kits | [HorizonX](https://horizonx.so/) | [Website](https://horizonx.so/) |
| 3 | Libraries.dev | Small React effects such as thinking orbs, voice rings, liquid metal and border beams | [Libraries.dev](https://libraries.dev/) | [GitHub skill](https://github.com/Jakubantalik/Libraries.dev) |
| 4 | Bencho | Playful interactive React blocks, hover/drag/type interactions and sound | [Bencho](https://bencho.dev/) | [Website](https://bencho.dev/) |
| 5 | BoardUI | Dashboard components, charts, data tables, calendars and AI interface elements | [BoardUI](https://www.boardui.com/) | [Installation](https://www.boardui.com/) |
| 6 | beUI | Animated React and React Native components built with Framer Motion and Tailwind CSS | [beUI](https://beui.dev/) | [GitHub skill](https://github.com/starc007/ui-components) |
| 7 | Transitions.dev | UI state transitions and motion recipes for menus, loading states and interactions | [Transitions.dev](https://transitions.dev/) | [GitHub skill](https://github.com/Jakubantalik/transitions.dev) |
| 8 | Arc UI | Animated components and data blocks such as command palettes, dialogs, tabs and kanban boards | [Arc UI](https://uiarc.dev/) | [Website and docs](https://uiarc.dev/) |
| 9 | Kobra | Motion-rich shadcn components with sound and polished visual effects | [Kobra](https://kobra.systems/) | [Website](https://kobra.systems/) |
| 10 | Evil Charts | Animated charts for dashboards: area, bar, line, pie, radar and Sankey | [Evil Charts](https://evilcharts.com/) | [GitHub repository](https://github.com/legions-developer/evilcharts) |

## Agent / CLI setup references

These are the install commands published by the respective projects or guide. Run them from the relevant project directory, and review the package documentation before installation.

### Libraries.dev
```bash
npx skills add Jakubantalik/Libraries.dev
npm install thinking-orbs
npm install border-beam
```

### BoardUI
```bash
claude mcp add boardui -- npx -y boardui@latest mcp
npx boardui@latest init
npx boardui@latest add button select date-picker
```

### beUI
```bash
npx skills add starc007/ui-components --skill beui
bunx --bun shadcn add @beui/button-base
```

### Transitions.dev
```bash
npx skills add Jakubantalik/transitions.dev
npx transitions-dev add --free
```

### Arc UI
```bash
claude mcp add --transport http arc https://uiarc.dev/api/mcp
npx shadcn@latest add @uiarc/button
```

### Kobra
```bash
npx shadcn@latest add @kobra/halftone-dots
```

### Evil Charts
Example Recharts installation:
```bash
npm install recharts
npx shadcn@latest add @evilcharts/recharts-area-chart
```

For affectUI, HorizonX and Bencho, use the current installation or MCP instructions on their official websites; commands and access requirements may vary by component or plan.

## Quick licence and pricing notes

The source guide describes the following free-access/licence position. Treat this as a starting point, not legal advice or a substitute for checking the current terms:

| Library | Free access described in the guide | Important restriction / note |
|---|---|---|
| affectUI | 75 items under MIT | Other items are paid |
| HorizonX | No free tier listed | Subscription; commercial licence included in listed plans |
| Libraries.dev | Nine npm libraries under MIT | Some on-device models are personal/non-commercial only |
| Bencho | Selection of free blocks and sounds | Check terms for each block |
| BoardUI | Free Starter tier | Pro components require a Pro licence |
| beUI | Public library under MIT | Premium content is paid |
| Transitions.dev | Free skill and free transition recipes | Pro items require account/access; verify licence |
| Arc UI | 124 components and 22 blocks under MIT | Pro source requires a paid licence |
| Kobra | 11 free components | Free licence is personal-use only |
| Evil Charts | GitHub source under MIT | Check dependencies and third-party licences |

## Recommended workflow

1. Choose one primary component library for a project to keep the design consistent.
2. Check framework, React, Tailwind and dependency requirements before installing.
3. Read the component's licence and attribution requirements.
4. Install only the components you need rather than adding every package to one project.
5. Test responsive behaviour, accessibility and reduced-motion preferences.

## Source

This directory was compiled from [AOTP — Ten UI Libraries to Kill AI Slop](https://theaotp.com/ui-libraries/). The libraries listed above are independent third-party projects and are not owned by this repository.

Last reviewed: 23 December 2026.
