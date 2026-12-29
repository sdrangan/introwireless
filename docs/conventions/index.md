---
title: Conventions
parent: Introduction to Wireless
nav_order: 6
---

# Conventions

Books and tools disagree about signs, angles and factors of two. This course uses the choices below
everywhere: slides, demos, labs and questions.

**Using an AI assistant?** Give it this page. It knows the subject, but not which conventions we chose.

## Signals

| Quantity | In this course | Watch for |
|---|---|---|
| Phasor <i>V</i> | RMS: <i>v</i>(<i>t</i>) = √2 Re{<i>V</i> e<sup>j2π<i>ft</i></sup>} | Many books use the peak, so their powers have an extra ½ |
| Power | &#124;<i>V</i>&#124;² / <i>R</i>, with no ½ | |
| Delay by τ | Multiply by e<sup>−j2π<i>f</i>τ</sup> | Physics texts often use the opposite sign |
| Waves at a port <i>a</i>, <i>b</i> | &#124;<i>a</i>&#124;² is the power going in, and &#124;<i>b</i>&#124;² the power coming out | |
| <i>Z</i><sub>ref</sub> | Reference impedance for <i>a</i>, <i>b</i> and <i>S</i> | |
| <i>Z</i><sub>0</sub> | Characteristic impedance of a line, and nothing else | Other texts use it for both |

## Waves and antennas

| Quantity | In this course | Watch for |
|---|---|---|
| Field <b>E</b> | RMS phasor, in V/m | The peak field is √2 larger |
| Wave traveling toward +<i>x</i> | e<sup>−j<i>kx</i></sup>, with <i>k</i> = 2π/λ | Toward −<i>x</i>, the sign is plus |
| Radiation density <i>S</i> | W/m² | Balanis writes <i>W</i> |
| Radiation intensity <i>U</i> | W/sr. <i>U</i> = <i>r</i>²<i>S</i> | |
| Directivity <i>D</i> | Compared with an isotropic antenna, in dBi | |
| Gain <i>G</i> | Directivity times efficiency | Mismatch and polarization are separate |
| Polarization V, H | V is the part of <b>E</b> along +θ̂, and H the part along +φ̂ | θ̂ points **down** on the horizon. Some books use −θ̂: same gain, opposite sign |
| <i>D</i><sub>V</sub>, <i>D</i><sub>H</sub> | Each part compared with the **total** radiated power, so <i>D</i> = <i>D</i><sub>V</sub> + <i>D</i><sub>H</sub> | |
| Complex field pattern <i>C</i><sub>V</sub>, <i>C</i><sub>H</sub> | The far field without its distance factor, scaled so that &#124;<i>C</i><sub>V</sub>&#124;² = <i>D</i><sub>V</sub> | Sionna and the labs write <i>C</i><sub>θ</sub>, <i>C</i><sub>φ</sub>. Sionna **conjugates** the receive pattern, which matters for circular polarization |
| Distance, antenna size | <i>r</i> and <i>d</i> on the slides | The antenna demo uses <i>d</i> for distance |
| Path loss <i>L</i> | A positive number of dB, which we subtract | Sionna gives the path gain, which is −<i>L</i> plus the antenna gains |

## Directions and orientation

| Quantity | In this course | Watch for |
|---|---|---|
| θ | **Inclination**, from the <i>z</i> axis, 0 to 180°. The horizon is 90° | Elevation is 90° − θ. MATLAB uses elevation |
| φ | **Azimuth**, around <i>z</i> from the <i>x</i> axis | |
| Boresight | Along the device's own <i>x</i> axis | |
| Orientation | Yaw, pitch, roll. <i>R</i> = <i>R</i><sub><i>z</i></sub><i>R</i><sub><i>y</i></sub><i>R</i><sub><i>x</i></sub> | A positive pitch points **down** |
| Frames | A prime means the antenna's own frame: <b>v</b>′ = <i>R</i><sup>T</sup><b>v</b> | |

These are also the conventions of Sionna and 3GPP TR 38.901.

## Code

| Tool | Convention |
|---|---|
| SciPy | `Rotation.from_euler("ZYX", [yaw, pitch, roll], degrees=True)`. The capitals matter |
| Sionna | `orientation` is `[yaw, pitch, roll]` in **radians** |
| NumPy | `np.log10` for dB. `np.log` is the natural logarithm |
