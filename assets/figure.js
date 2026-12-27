// Shared by the small live figures: settings, drawing, motion, and arrow keys.
const FIG = {
  q: new URLSearchParams(location.search),
  num(k, d, lo, hi) { const v = parseFloat(this.q.get(k)); return Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : d; },
  $: i => document.getElementById(i),
  path: pts => 'M' + pts.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L'),
  arrow(x1, y1, x2, y2, c, w = 4) {
    const a = Math.atan2(y2 - y1, x2 - x1), L = Math.hypot(x2 - x1, y2 - y1);
    if (L < 2) return '';
    const h = Math.min(12, L * .6), bx = x2 - h * Math.cos(a), by = y2 - h * Math.sin(a), px = h * .5 * Math.sin(a), py = -h * .5 * Math.cos(a);
    return `<path d="M${x1} ${y1}L${bx} ${by}" stroke="${c}" stroke-width="${w}"/><path d="M${x2} ${y2}L${bx + px} ${by + py}L${bx - px} ${by - py}Z" fill="${c}"/>`;
  },
  // Runs step(seconds) until the button is pressed. Starts paused with ?play=0 or reduced motion.
  motion(button, step) {
    let on = this.q.get('play') !== '0' && !matchMedia('(prefers-reduced-motion:reduce)').matches, t = 0, last = 0;
    const tick = now => { if (!on) return; t += Math.min(.1, (now - last) / 1000); last = now; step(t); requestAnimationFrame(tick); };
    const start = () => { last = performance.now(); requestAnimationFrame(tick); };
    const label = () => button.textContent = on ? 'Pause' : 'Play';
    button.onclick = () => { on = !on; label(); if (on) start(); };
    label(); step(0); if (on) start();
    return () => step(t);
  },
};
// Inside a slide, pass arrow keys on to the deck.
addEventListener('keydown', e => { if (parent !== self && !/INPUT|SELECT/.test(e.target.tagName) && /^Arrow(Left|Right)$/.test(e.key)) parent.postMessage(JSON.stringify({ method: e.key === 'ArrowLeft' ? 'prev' : 'next' }), '*'); });
