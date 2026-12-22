/* Infinity Hero Effects — sequence controller and pointer utilities. */
export const easing = {
  linear: t => t,
  smooth: t => t * t * (3 - 2 * t),
  swift: t => 1 - Math.pow(1 - t, 3),
  soft: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2
};

export const clamp = (v, min = 0, max = 1) => Math.max(min, Math.min(max, v));
export const lerp = (a, b, t) => a + (b - a) * t;

export function waitForPage() {
  return Promise.all([
    document.fonts?.ready || Promise.resolve(),
    ...[...document.images].map(img => img.decode?.().catch(() => {}) || Promise.resolve())
  ]).then(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
}

export function createEffectSequence(effects, options = {}) {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let state = 0, cancelled = false;
  const setState = n => {
    state = clamp(n, 0, effects.length);
    effects.forEach((fx, i) => fx.apply(i < state ? 1 : 0));
    options.onState?.(state);
  };
  const animate = (fx, from = 0, to = 1) => new Promise(resolve => {
    const start = performance.now(), duration = Math.max(1, (fx.duration || .9) * 1000);
    const curve = easing[fx.easing] || easing.smooth;
    const frame = now => {
      if (cancelled) return resolve();
      const t = clamp((now - start) / duration);
      fx.apply(lerp(from, to, curve(t)));
      if (t < 1) requestAnimationFrame(frame); else resolve();
    };
    requestAnimationFrame(frame);
  });
  return {
    get state() { return state; },
    set: setState,
    async play({ initialDelay = 700, gap = 450 } = {}) {
      if (reduced) { setState(effects.length); return; }
      cancelled = false;
      await new Promise(r => setTimeout(r, initialDelay));
      for (let i = state; i < effects.length && !cancelled; i++) {
        await animate(effects[i]);
        state = i + 1;
        options.onState?.(state);
        if (gap && i < effects.length - 1) await new Promise(r => setTimeout(r, gap));
      }
    },
    stop() { cancelled = true; },
    replay() { cancelled = false; setState(0); return this.play(); }
  };
}

export function pointerFollower(element, { strength = .7, speed = 7, period = 8 } = {}) {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const touch = matchMedia('(hover: none)').matches;
  const point = { x: 0, y: 0, targetX: 0, targetY: 0 };
  let hasPointer = false, last = performance.now();
  element.addEventListener('pointermove', event => {
    if (reduced || event.pointerType === 'touch') return;
    const rect = element.getBoundingClientRect();
    point.targetX = clamp(((event.clientX - rect.left) / rect.width - .5) * 2, -1, 1);
    point.targetY = clamp(((event.clientY - rect.top) / rect.height - .5) * 2, -1, 1);
    hasPointer = true;
  });
  return {
    update(now = performance.now()) {
      const dt = Math.min(.05, (now - last) / 1000); last = now;
      if (!reduced && (touch || !hasPointer)) {
        const phase = now / 1000 * Math.PI * 2 / period;
        point.targetX = Math.sin(phase) * strength;
        point.targetY = Math.sin(phase * 2) * strength * .42;
      }
      const k = 1 - Math.exp(-speed * dt);
      point.x += (point.targetX - point.x) * k;
      point.y += (point.targetY - point.y) * k;
      return point;
    }
  };
}

export function mountParallax(layers, { strength = 22, zoom = 1.035, host = document } = {}) {
  const root = host.querySelector('[data-hero-parallax]') || host.documentElement;
  const follower = pointerFollower(root);
  let active = true;
  const tick = now => {
    if (!active) return;
    const p = follower.update(now);
    layers.forEach(layer => {
      const depth = Number(layer.dataset.depth || 0.5);
      const x = -p.x * strength * depth, y = -p.y * strength * depth * .55;
      const scale = 1 + (zoom - 1) * depth;
      layer.style.transform = `translate3d(${x}px,${y}px,0) scale(${scale})`;
    });
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
  return () => { active = false; layers.forEach(layer => layer.style.transform = ''); };
}