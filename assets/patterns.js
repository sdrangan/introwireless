// Antenna patterns used by the live figures. Angles in degrees, gain in dBi.
// Main direction is +x: theta = 90, phi = 0. theta is measured from the z axis.
const PAT = {
  // 3GPP TR 38.901, Tables 7.3-1 (base station) and 7.3-2 (handset)
  element(th, ph, bw, amax, gmax) {
    const p = ((ph + 180) % 360 + 360) % 360 - 180, a = Math.min(12 * (p / bw) ** 2, amax), v = Math.min(12 * ((th - 90) / bw) ** 2, amax);
    return gmax - Math.min(a + v, amax);
  },
  LIST: {
    iso: { name: 'Isotropic', g: () => 0, note: 'The same in every direction. No real antenna does this. It is the reference for dBi.' },
    dipole: { name: 'Half-wave dipole', g(th) { const t = th * Math.PI / 180, s = Math.sin(t); return s < 1e-6 ? -60 : 10 * Math.log10(1.643 * (Math.cos(Math.PI / 2 * Math.cos(t)) / s) ** 2 + 1e-6); }, note: 'A donut around the wire, which lies along z. Nothing goes out of the ends.' },
    bs: { name: '3GPP base station', g: (th, ph) => PAT.element(th, ph, 65, 30, 8), note: 'One wide beam, 65° across. The average is below 0 dB, so the model has loss built in.' },
    ue: { name: '3GPP handset', g: (th, ph) => PAT.element(th, ph, 125, 22.5, 5.3), note: 'A very wide beam, 125° across, and weak behind. The average is 0 dB: no loss.' },
  },
  average(g) { let s = 0, w = 0; for (let t = 1; t < 180; t += 2) for (let p = -179; p < 180; p += 2) { const c = Math.sin(t * Math.PI / 180); s += c * 10 ** (g(t, p) / 10); w += c; } return 10 * Math.log10(s / w); },
};
