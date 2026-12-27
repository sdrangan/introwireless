// Shared physics and drawing for the multipath figures. Distances in m, time in ns, frequency in GHz.
const MP = (() => {
  const C = 0.299792458, FC = 2.4, LAMBDA = C / FC;
  const COLORS = ['#57068C', '#B4570F', '#138A80', '#A3195B', '#1F5FA8'];
  // Walls are infinite planes x=at or y=at. Each gives one reflection (image method).
  const SCENES = {
    room: { w: 12, h: 7, tx: [3, 1.2], rx: [8.5, 4.2], gamma: -0.8,
      walls: [['y', 0], ['y', 7], ['x', 0], ['x', 12]] },
    wall: { w: 12, h: 7, tx: [2, 3.5], rx: [8, 3.5], gamma: -0.875, walls: [['x', 10.25]] },
  };
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);

  // Path list. Gains are relative to the direct path; delays are excess delays.
  function paths(scene, rx) {
    const { tx, gamma, walls } = scene, d0 = dist(tx, rx);
    const out = [{ d: d0, g: 1, tau: 0, pts: [tx, rx] }];
    for (const [axis, at] of walls) {
      const k = axis === 'x' ? 0 : 1, img = [...tx];
      img[k] = 2 * at - tx[k];
      const d = dist(img, rx), s = (at - img[k]) / (rx[k] - img[k]);
      const hit = [img[0] + s * (rx[0] - img[0]), img[1] + s * (rx[1] - img[1])];
      out.push({ d, g: gamma * d0 / d, tau: (d - d0) / C, pts: [tx, hit, rx] });
    }
    return out;
  }
  // Raised cosine pulse, roll-off 0.5, t in units of 1/B. Its half-amplitude bandwidth is B.
  function pulse(t) {
    if (Math.abs(t) < 1e-6) return 1;
    const den = 1 - t * t;
    if (Math.abs(den) < 1e-6) return 0;
    return Math.sin(Math.PI * t) / (Math.PI * t) * Math.cos(Math.PI * t / 2) / den;
  }
  // |h(tau)| seen by a receiver of bandwidth B (GHz)
  function response(ps, B, tau) {
    let re = 0, im = 0;
    for (const p of ps) {
      const a = p.g * pulse(B * (tau - p.tau)), ph = -2 * Math.PI * FC * p.tau;
      re += a * Math.cos(ph); im += a * Math.sin(ph);
    }
    return Math.hypot(re, im);
  }
  const line = pts => pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');

  function drawRoom(svg, scene, rx) {
    const S = 100, X = p => p[0] * S, Y = p => (scene.h - p[1]) * S, ps = paths(scene, rx);
    svg.setAttribute('viewBox', `-14 -14 ${scene.w * S + 28} ${scene.h * S + 28}`);
    let h = `<rect width="${scene.w * S}" height="${scene.h * S}" fill="#EEE9F4"/>`;
    for (const [axis, at] of scene.walls) h += axis === 'x'
      ? `<rect x="${at * S - 7}" y="-7" width="14" height="${scene.h * S + 14}" fill="#5A6B85"/>`
      : `<rect x="-7" y="${Y([0, at]) - 7}" width="${scene.w * S + 14}" height="14" fill="#5A6B85"/>`;
    ps.forEach((p, i) => {
      // In the one-wall scene the reflection lies on top of the direct path, so lift it a little.
      const lift = scene === SCENES.wall && i ? -26 : 0;
      const q = p.pts.map((a, j) => [X(a), Y(a) + (j === 2 || j === 1 ? lift : 0)]);
      if (lift) q[0][1] += lift;
      h += `<path d="${line(q)}" fill="none" stroke="${COLORS[i]}" stroke-width="${i ? 5 : 8}"/>`;
    });
    const dot = (p, t, c, id) => `<g id="${id}"><circle cx="${X(p)}" cy="${Y(p)}" r="60" fill="transparent"/><circle cx="${X(p)}" cy="${Y(p)}" r="24" fill="${c}" stroke="#fff" stroke-width="5"/><text x="${X(p)}" y="${Y(p) + 66}" text-anchor="middle" font-size="38" font-weight="700" fill="#2A0D45" stroke="#EEE9F4" stroke-width="9" paint-order="stroke">${t}</text></g>`;
    svg.innerHTML = h + dot(scene.tx, 'TX', '#2A0D45', 'tx') + dot(rx, 'RX', '#57068C', 'rx');
    return ps;
  }

  // Impulse response: coloured sticks are the true paths, the curve is what bandwidth B shows.
  function drawCIR(svg, ps, B, label = true) {
    const W = 600, H = 215, L = 46, R = 588, T = 14, Bt = 172, t0 = -40, t1 = 60, top = 1.8;
    const x = t => L + (t - t0) / (t1 - t0) * (R - L), y = v => Bt - v / top * (Bt - T);
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    let h = '';
    for (const v of [0, 1]) h += `<path d="M${L} ${y(v)}H${R}" stroke="#D3C8DE"/><text x="${L - 8}" y="${y(v) + 6}" text-anchor="end">${v}</text>`;
    for (const t of [-40, -20, 0, 20, 40, 60]) h += `<text x="${x(t)}" y="${Bt + 20}" text-anchor="${t === 60 ? 'end' : 'middle'}">${t}</text>`;
    if (label) h += `<text x="${(L + R) / 2}" y="${H - 4}" text-anchor="middle">Excess delay (ns)</text>`;
    const pts = [];
    for (let i = 0; i <= 500; i++) { const t = t0 + (t1 - t0) * i / 500; pts.push([x(t), y(response(ps, B, t))]); }
    h += `<path d="${line(pts)}L${R} ${Bt}L${L} ${Bt}Z" fill="#2A0D45" opacity=".1"/>`;
    ps.forEach((p, i) => { h += `<path d="M${x(p.tau)} ${Bt}V${y(Math.abs(p.g))}" stroke="${COLORS[i]}" stroke-width="4"/><circle cx="${x(p.tau)}" cy="${y(Math.abs(p.g))}" r="5.5" fill="${COLORS[i]}"/>`; });
    svg.innerHTML = h + `<path d="${line(pts)}" fill="none" stroke="#2A0D45" stroke-width="2.5"/>`;
  }

  // Gain in dB of the tap at the direct-path delay, relative to the direct path alone.
  const tapDb = (scene, rx, B) => 20 * Math.log10(Math.max(response(paths(scene, rx), B, 0), 1e-3));
  function drawFading(svg, scene, base, B, cm) {
    const W = 600, H = 215, L = 46, R = 588, T = 14, Bt = 172;
    const x = c => L + (c + 25) / 50 * (R - L), y = v => Bt - (Math.max(-25, Math.min(8, v)) + 25) / 33 * (Bt - T);
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    let h = '';
    for (const v of [0, -10, -20]) h += `<path d="M${L} ${y(v)}H${R}" stroke="#D3C8DE"/><text x="${L - 8}" y="${y(v) + 6}" text-anchor="end">${v}</text>`;
    for (const c of [-20, -10, 0, 10, 20]) h += `<text x="${x(c)}" y="${Bt + 20}" text-anchor="middle">${c}</text>`;
    const pts = [];
    for (let c = -25; c <= 25; c += .1) pts.push([x(c), y(tapDb(scene, [base[0] + c / 100, base[1]], B))]);
    h += `<text x="${(L + R) / 2}" y="${H - 4}" text-anchor="middle">Receiver movement (cm)</text><path d="${line(pts)}" fill="none" stroke="#2A0D45" stroke-width="2.5"/>`;
    const g = tapDb(scene, [base[0] + cm / 100, base[1]], B);
    svg.innerHTML = h + `<path d="M${x(cm)} ${T}V${Bt}" stroke="#57068C" stroke-dasharray="4 4"/><circle cx="${x(cm)}" cy="${y(g)}" r="8" fill="#57068C" stroke="#fff" stroke-width="2"/>`;
    return g;
  }
  return { C, FC, LAMBDA, SCENES, COLORS, paths, pulse, response, tapDb, drawRoom, drawCIR, drawFading };
})();
if (typeof module !== 'undefined') module.exports = MP;
