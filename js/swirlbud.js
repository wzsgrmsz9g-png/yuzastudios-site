'use strict';

/* Swirlbud parent page: sweep-to-color web illustration (made-up art, not an app screen).
   The canvas is a white cover over the photo; brush strokes wear it away. The line art
   sits on top (multiply) so outlines stay while colors come back.
   No storage, no cookies, no network calls. */
(() => {
  const root = document.querySelector('[data-sb-reveal]');
  if (!root) return;
  const canvas = root.querySelector('canvas');
  const ink = root.querySelector('.sbr-ink');
  const actions = root.querySelector('.sbr-actions');
  const ctx = canvas && canvas.getContext('2d');
  if (!ctx || !ink) return;
  const W = canvas.width;
  const H = canvas.height;
  const RADIUS = 34;
  const STEP = 3;
  const SLOP = 8;    /* screen px a finger travels before its direction is read */
  const STEEP = 3;   /* within about 18 degrees of straight up or down is a page scroll */

  /* one soft dot, reused for every bristle */
  const dot = document.createElement('canvas');
  dot.width = dot.height = 32;
  const dctx = dot.getContext('2d');
  const soft = dctx.createRadialGradient(16, 16, 0, 16, 16, 16);
  soft.addColorStop(0, 'rgba(0,0,0,1)');
  soft.addColorStop(0.65, 'rgba(0,0,0,0.65)');
  soft.addColorStop(1, 'rgba(0,0,0,0)');
  dctx.fillStyle = soft;
  dctx.fillRect(0, 0, 32, 32);

  /* seeded, so the opening strokes look the same on every visit */
  let seed = 1;
  const rand = () => {
    seed = (seed * 48271) % 2147483647;
    return seed / 2147483647;
  };

  const newBrush = (at) => {
    const bristles = [];
    for (let i = 0; i < 42; i += 1) {
      const angle = rand() * Math.PI * 2;
      const reach = Math.sqrt(rand()) * RADIUS;
      bristles.push({
        x: Math.cos(angle) * reach,
        y: Math.sin(angle) * reach,
        r: 3 + rand() * 7,
        a: (0.06 + rand() * rand() * 0.34) * (1 - 0.35 * (reach / RADIUS)),
        lag: rand() * 70,
        tail: rand() * 46,
      });
    }
    return {
      bristles,
      phase: rand() * 6.28,
      bend: 5 + rand() * 5,
      travel: 0,
      pos: { x: at.x, y: at.y },
      mid: { x: at.x, y: at.y },
      prev: { x: at.x, y: at.y },
      dir: { x: 0.55, y: -0.83 },
    };
  };

  const stamp = (brush, p, only) => {
    /* slow drift, so even a ruler-straight drag bends a little */
    const dx = Math.sin(brush.travel / 95 + brush.phase) * brush.bend;
    const dy = Math.cos(brush.travel / 130 + brush.phase) * brush.bend;
    brush.bristles.forEach((b) => {
      const fade = only ? only(b) : Math.min(1, Math.max(0, (brush.travel - b.lag * 0.5) / (10 + b.lag)));
      if (fade <= 0) return;
      ctx.globalAlpha = b.a * fade;
      ctx.drawImage(dot, p.x + b.x + dx - b.r, p.y + b.y + dy - b.r, b.r * 2, b.r * 2);
    });
  };

  /* quadratic curve through the midpoints: no corners, however fast the drag */
  const curve = (brush, from, control, to) => {
    const length = Math.hypot(control.x - from.x, control.y - from.y) + Math.hypot(to.x - control.x, to.y - control.y);
    const steps = Math.max(1, Math.ceil(length / STEP));
    let last = from;
    ctx.globalCompositeOperation = 'destination-out';
    for (let i = 1; i <= steps; i += 1) {
      const t = i / steps;
      const u = 1 - t;
      const p = {
        x: u * u * from.x + 2 * u * t * control.x + t * t * to.x,
        y: u * u * from.y + 2 * u * t * control.y + t * t * to.y,
      };
      const seg = Math.hypot(p.x - last.x, p.y - last.y);
      if (seg > 0.01) {
        brush.travel += seg;
        brush.dir = { x: (p.x - last.x) / seg, y: (p.y - last.y) / seg };
        stamp(brush, p);
      }
      last = p;
    }
    ctx.globalAlpha = 1;
  };

  const moveTo = (brush, target, ease) => {
    brush.prev = brush.pos;
    brush.pos = {
      x: brush.pos.x + (target.x - brush.pos.x) * ease,
      y: brush.pos.y + (target.y - brush.pos.y) * ease,
    };
    const mid = { x: (brush.prev.x + brush.pos.x) / 2, y: (brush.prev.y + brush.pos.y) / 2 };
    curve(brush, brush.mid, brush.prev, mid);
    brush.mid = mid;
  };

  /* lift the brush: finish the path, then let each bristle trail off at its own length */
  const lift = (brush) => {
    curve(brush, brush.mid, brush.pos, brush.pos);
    ctx.globalCompositeOperation = 'destination-out';
    for (let d = STEP; d <= 46; d += STEP) {
      brush.travel += STEP;
      stamp(brush, { x: brush.pos.x + brush.dir.x * d, y: brush.pos.y + brush.dir.y * d },
        (b) => (d < b.tail ? 1 - d / b.tail : 0));
    }
    ctx.globalAlpha = 1;
  };

  const sweep = (from, control, to) => {
    const brush = newBrush(from);
    curve(brush, from, control, to);
    brush.pos = to;
    lift(brush);
  };

  const reset = () => {
    seed = 20261223;
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    ctx.fillStyle = '#fff';
    ctx.fillRect(0, 0, W, H);
    /* a few starter sweeps over the cat, so the idea reads before anyone touches it */
    [
      [214, 440, 246, 352, 330, 282],
      [262, 508, 330, 368, 446, 232],
      [372, 500, 412, 420, 486, 352],
      [420, 420, 468, 290, 590, 188],
      [476, 512, 540, 388, 640, 296],
      [586, 486, 622, 398, 716, 292],
      [672, 488, 690, 446, 744, 392],
    ].forEach(([ax, ay, bx, by, cx, cy]) => sweep({ x: ax, y: ay }, { x: bx, y: by }, { x: cx, y: cy }));
  };

  const point = (e) => {
    const box = canvas.getBoundingClientRect();
    return { x: (e.clientX - box.left) * (W / box.width), y: (e.clientY - box.top) * (H / box.height) };
  };

  /* { id, brush, at, moved, from, way, held }
     way:  '' until a finger stroke shows its direction, then 'paint' or 'scroll'
     held: points of a finger stroke that has not been painted yet */
  let active = null;

  /* one decision per stroke, made once: holding the page and painting both follow it */
  const decide = (x, y) => {
    if (!active.way) {
      const dx = x - active.from.x;
      const dy = y - active.from.y;
      if (Math.hypot(dx, dy) >= SLOP) active.way = Math.abs(dy) > Math.abs(dx) * STEEP ? 'scroll' : 'paint';
    }
    return active.way;
  };

  const paintTo = (next) => {
    active.moved += Math.hypot(next.x - active.at.x, next.y - active.at.y);
    active.at = next;
    moveTo(active.brush, next, 0.6);
  };

  const end = (e, cancelled) => {
    if (!active || e.pointerId !== active.id) return;
    const { brush, at, moved, held } = active;
    active = null;
    if (held && cancelled) return; /* the page took the swipe: leave no paint */
    if (moved > 8) {
      moveTo(brush, at, 1);
      lift(brush);
    } else if (!cancelled) {
      /* a tap leaves a short slanted dab, never a round stamp */
      sweep({ x: at.x - 34, y: at.y + 44 }, { x: at.x - 10, y: at.y - 4 }, { x: at.x + 36, y: at.y - 42 });
    }
  };

  const start = () => {
    reset();
    root.classList.add('is-live');
    if (actions) actions.hidden = false;
    canvas.addEventListener('pointerdown', (e) => {
      if (active || e.button !== 0) return;
      const at = point(e);
      active = {
        id: e.pointerId,
        brush: newBrush(at),
        at,
        moved: 0,
        from: { x: e.clientX, y: e.clientY },
        way: e.pointerType === 'touch' ? '' : 'paint',
        held: e.pointerType === 'touch' ? [] : null,
      };
      canvas.setPointerCapture(e.pointerId);
    });
    canvas.addEventListener('pointermove', (e) => {
      if (!active || e.pointerId !== active.id) return;
      const samples = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
      let points = (samples.length ? samples : [e]).map(point);
      if (active.held) {
        active.held.push(...points);
        const way = decide(e.clientX, e.clientY);
        if (way === 'scroll') active = null;
        if (way !== 'paint') return;
        points = active.held;
        active.held = null;
      }
      points.forEach(paintTo);
    });
    /* up-and-down swipes scroll the page; once a stroke is painting, the page stays put */
    canvas.addEventListener('touchmove', (e) => {
      if (!active || e.touches.length !== 1 || !e.cancelable) return;
      if (decide(e.touches[0].clientX, e.touches[0].clientY) === 'paint') e.preventDefault();
    }, { passive: false });
    canvas.addEventListener('pointerup', (e) => end(e, false));
    canvas.addEventListener('pointercancel', (e) => end(e, true));
    root.querySelector('[data-sb-show]').addEventListener('click', () => ctx.clearRect(0, 0, W, H));
    root.querySelector('[data-sb-reset]').addEventListener('click', reset);
  };
  if (ink.complete && ink.naturalWidth) start();
  else ink.addEventListener('load', start, { once: true });
})();
