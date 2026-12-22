/* Independent Canvas/CSS effect builders for Infinity Hero Effects. */
import { clamp, lerp } from './infinity-hero.js';

function canvasLayer(element) {
  let canvas = element.querySelector('canvas');
  if (!canvas) { canvas = document.createElement('canvas'); element.append(canvas); }
  const ctx = canvas.getContext('2d');
  const resize = () => {
    const r = element.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.round(r.width * dpr));
    canvas.height = Math.max(1, Math.round(r.height * dpr));
    canvas.style.width = r.width + 'px'; canvas.style.height = r.height + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { width: r.width, height: r.height };
  };
  return { canvas, ctx, resize };
}

export function grainGradient(element, { colors = ['#f4eee3','#d8c7ad','#927d68'], grain = .12, angle = 135 } = {}) {
  element.style.background = `linear-gradient(${angle}deg,${colors.join(',')})`;
  const { canvas, ctx, resize } = canvasLayer(element);
  const paint = () => {
    const { width, height } = resize();
    const image = ctx.createImageData(width, height);
    for (let i = 0; i < image.data.length; i += 4) {
      const n = (Math.random() - .5) * 255 * grain;
      image.data[i] = 128 + n; image.data[i+1] = 128 + n; image.data[i+2] = 128 + n;
      image.data[i+3] = 24;
    }
    ctx.putImageData(image, 0, 0);
  };
  paint();
  const observer = new ResizeObserver(paint); observer.observe(element);
  return { apply: p => { element.style.opacity = 1; canvas.style.opacity = p; }, destroy: () => observer.disconnect() };
}

export function prismGlass(element, { ribs = 24, tint = 'rgba(255,255,255,.12)' } = {}) {
  const { ctx, resize } = canvasLayer(element);
  const paint = () => {
    const { width, height } = resize();
    ctx.clearRect(0,0,width,height);
    ctx.fillStyle = tint; ctx.fillRect(0,0,width,height);
    for (let i=0;i<ribs;i++) {
      const x = i * width / ribs;
      const w = width / ribs;
      const g = ctx.createLinearGradient(x,0,x+w,0);
      g.addColorStop(0,'rgba(0,0,0,.18)'); g.addColorStop(.28,'rgba(255,255,255,.26)');
      g.addColorStop(.65,'rgba(255,255,255,.04)'); g.addColorStop(1,'rgba(0,0,0,.12)');
      ctx.fillStyle = g; ctx.fillRect(x,0,w,height);
    }
  };
  paint(); new ResizeObserver(paint).observe(element);
  return { apply: p => { element.style.opacity = p; element.style.transform = `translateX(${(1-p)*18}px)`; } };
}

export function backgroundTypography(element, text, { angle = -7 } = {}) {
  element.textContent = text;
  element.style.transform = `rotate(${angle}deg) translateY(12px)`;
  element.style.clipPath = 'inset(0 100% 0 0)';
  return { apply: p => { element.style.clipPath = `inset(0 ${(1-p)*100}% 0 0)`; element.style.opacity = p; } };
}

export function paperBend(element, { amount = 18, edge = 'bottom' } = {}) {
  element.style.transformOrigin = edge === 'top' ? '50% 0%' : '50% 100%';
  return { apply: p => {
    const a = (1-p) * amount;
    element.style.transform = `perspective(900px) rotateX(${edge === 'top' ? -a : a}deg) scaleY(${1 - Math.abs(a)/500})`;
    element.style.filter = `drop-shadow(0 ${p*14}px ${p*18}px rgba(0,0,0,.18))`;
  }};
}

export function brushReveal(element, { image, direction = 'right' } = {}) {
  if (image) element.style.backgroundImage = `url("${image}")`;
  element.style.backgroundRepeat = 'no-repeat';
  const vertical = direction === 'down' || direction === 'up';
  return { apply: p => {
    const n = (1-p)*100;
    const inset = direction === 'left' ? `0 0 0 ${n}%` :
      direction === 'up' ? `${n}% 0 0 0` :
      direction === 'down' ? `0 0 ${n}% 0` : `0 ${n}% 0 0`;
    element.style.clipPath = `inset(${inset})`;
    element.style.opacity = p;
  }};
}

export function proceduralClouds(element, { density = 5, opacity = .5, speed = 22 } = {}) {
  element.replaceChildren();
  for (let i=0;i<density;i++) {
    const cloud = document.createElement('span');
    cloud.className = 'ihe-cloud';
    cloud.style.setProperty('--cloud-x', (i*23)%100 + '%');
    cloud.style.setProperty('--cloud-y', (12+(i*17)%62) + '%');
    cloud.style.setProperty('--cloud-scale', .65 + (i%3)*.35);
    cloud.style.setProperty('--cloud-duration', (speed+i*4) + 's');
    element.append(cloud);
  }
  return { apply: p => { element.style.opacity = p*opacity; element.style.animationPlayState = p ? 'running' : 'paused'; } };
}

export function volumetricRays(element, { color = 'rgba(255,239,205,.22)', origin = '50% 0%' } = {}) {
  element.style.setProperty('--ihe-ray-color', color);
  element.style.setProperty('--ihe-ray-origin', origin);
  return { apply: p => { element.style.opacity = p; element.style.transform = `scale(1,${.85 + .15*p})`; } };
}

export function depthParallax(layers, { maxShift = 28, maxScale = .08 } = {}) {
  layers.forEach((layer, index) => {
    layer.dataset.depth ||= String((index+1)/layers.length);
    layer.style.willChange = 'transform';
  });
  return { set: p => layers.forEach(layer => {
    const d = Number(layer.dataset.depth || .5);
    layer.style.setProperty('--ihe-depth', d);
    layer.style.setProperty('--ihe-shift', (maxShift*d*p) + 'px');
    layer.style.setProperty('--ihe-scale', 1 + maxScale*d*p);
  }) };
}

export function applyDepthMap(canvas, image, depthMap, { strength = 24 } = {}) {
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const draw = (dx = 0, dy = 0) => {
    const w = canvas.width, h = canvas.height;
    ctx.clearRect(0,0,w,h);
    const step = 3;
    for (let y=0;y<h;y+=step) for (let x=0;x<w;x+=step) {
      const sx = Math.min(depthMap.width-1, Math.max(0, Math.floor(x/w*depthMap.width)));
      const sy = Math.min(depthMap.height-1, Math.max(0, Math.floor(y/h*depthMap.height)));
      const depthCtx = applyDepthMap._ctx || (applyDepthMap._ctx = document.createElement('canvas').getContext('2d'));
      if (!applyDepthMap._ready) {
        depthCtx.canvas.width = depthMap.width; depthCtx.canvas.height = depthMap.height;
        depthCtx.drawImage(depthMap,0,0); applyDepthMap._pixels = depthCtx.getImageData(0,0,depthMap.width,depthMap.height).data;
        applyDepthMap._ready = true;
      }
      const z = applyDepthMap._pixels[(sy*depthMap.width+sx)*4]/255;
      const ox = Math.round(dx*z*strength), oy = Math.round(dy*z*strength);
      ctx.drawImage(image, x, y, step, step, x+ox, y+oy, step+1, step+1);
    }
  };
  return { draw };
}