---
name: factory-simulator
description: Build a miniature animated production line with a discrete-event simulation and transparent operational metrics.
---

# Factory Simulator

## Goal
Translate a production process into a browser-based factory visualization backed by a simple, inspectable simulation.

## Workflow
1. Ask for product, process stages, target production rate, shift duration, buffers, and known cycle times. If unknown, define editable assumptions.
2. Represent each station with cycle time, availability, capacity, queue, and status.
3. Implement a discrete-time or event-driven simulation. Keep simulation logic separate from rendering.
4. Calculate throughput, work-in-progress, utilization, queue length, downtime, and bottleneck from the simulation state.
5. Animate items moving through stations at a pace that communicates flow without implying real-time scale.
6. Add controls for play, pause, reset, speed, and scenario parameters.
7. Test conservation of items, queue limits, station blocking/starvation, and edge cases.

## Model integrity
- Display units and simulation time.
- Show assumptions and distinguish estimated inputs from measured data.
- Throughput must be computed from completed units, not decorative counters.
- Explain the bottleneck calculation and avoid unsupported business claims.

## Visual direction
Use a compact isometric or 2.5D miniature layout, clear station names, visible queues, and restrained status indicators. Include a readable 2D process list for accessibility.

## Deliverables
Runnable browser project, model assumptions, editable parameters, metric definitions, and test checklist.

## Example request
"Simulate a small bakery line with mixing, proofing, baking, cooling, and packing. Let me change cycle times and see throughput and the bottleneck update."
