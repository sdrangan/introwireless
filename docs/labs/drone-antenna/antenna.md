---
title: The Antenna
parent: "Lab 1: A Drone Antenna"
grand_parent: Labs
nav_order: 1
---

# Part 1: The Antenna Pattern

An electromagnetic simulator such as HFSS solves for the field around an antenna, with the drone's body
included. It saves the field in each direction to a file. You turn that file into an antenna that Sionna can use.

## The data

The file `uav_patch_bottom.csv.gz` has one row for each direction, in steps of 2 degrees. Each row has two
complex numbers:

| In the file | In the lab | Meaning |
|---|---|---|
| `TotV` | <i>E</i><sub>θ</sub> | The V part of the field, along the direction of increasing θ |
| `TotH` | <i>E</i><sub>φ</sub> | The H part, along the direction of increasing φ |

They are complex because the two parts are not in phase. That matters in Part 3, for polarization.

{: .warning }
> Look at the angles before you use them. In this file an elevation of +90 is **straight down**. In the course,
> θ is the inclination from straight up, so straight down is θ = 180°.

| Elevation in the file | Direction | θ in the course |
|---|---|---|
| −90° | Straight up | 0 |
| 0° | The horizon | π/2 |
| +90° | Straight down | π |

The file is a grid of **91 elevations by 181 azimuths**. The last azimuth, 360°, is the same direction as the first, and would
count twice, so the lab leaves it out. The tables that you use are **91 by 180**.

## Directivity

The file gives the field up to a scale factor, so its size alone means nothing. Directivity fixes that. It
compares the radiation intensity <i>U</i> in each direction with the average over the sphere:

<p style="text-align:center"><i>D</i>(θ, φ) = <i>U</i>(θ, φ) / <i>U</i><sub>avg</sub>, &nbsp;&nbsp; <i>U</i> ∝ |<i>E</i><sub>θ</sub>|² + |<i>E</i><sub>φ</sub>|²</p>

The average is over **solid angle**. The directions in the table are not spread evenly on the sphere: all 180
points of the last row are the same point. How much should each one count? The
[slides](../../../units/free-space/) have the integral.

Scale the fields, not only the power, and use **the same scale factor** for both. That keeps the ratio and the phase between V
and H, and so the polarization:

```python
self.C_theta = scale * self.E_theta
self.C_phi = scale * self.E_phi
```

Find the one number `scale` for which the total directivity, &#124;<i>C</i><sub>θ</sub>&#124;² + &#124;<i>C</i><sub>φ</sub>&#124;²,
has an average of 1 over the sphere, with each direction weighted by its solid angle. Then one line, which is given in `antenna.py`,
gives Sionna your antenna:

```python
register_grid_antenna("drone", self.C_theta, self.C_phi)
```

Sionna asks for directions between the points of the table, so this function interpolates. It is in `drone.py`.

**Test yourself.** Why is the average of a directivity over the sphere always 1?

## What you should get

<img src="images/patterns.png" alt="Two color maps of directivity in dBi, for V and H, against azimuth and inclination. Both are below -20 dBi near the top, which is straight up, and reach about 7 dBi near the bottom, which is straight down. In each, the strongest directions form two bands half a turn apart, and the bands of V fall between those of H." style="width: 900px; max-width: 100%">

* The bottom edge is straight down, and both patterns are strong there.
* Near the bottom, V is strong where H is weak. The last row is a single direction, and as φ goes around, the
  directions that we call V and H turn.
* Near the horizon, θ = 90°, the pattern has ripples, where the drone's body scatters the field.

## What to do

Write your code in `antenna.py`: step 1 in `read()`, step 2 in `scale()`, and step 3 in `show()`. In a class, a variable that
other steps use starts with `self.`, such as `self.C_theta`.

1. Find the inclination θ of each row, in radians, from the file's elevation, and keep it in `theta`. The rest of `read()` is
   given: it reads the file, and makes the complex fields `E_theta` and `E_phi` and the azimuth `phi`. Read those lines too,
   since you use these tables in the next steps.
2. Compute `scale`, so that the average total directivity over the sphere is 1. The lines that make `C_theta` (V) and
   `C_phi` (H) from it are given.
3. Plot the directivity in V, &#124;<i>C</i><sub>θ</sub>&#124;², and in H, &#124;<i>C</i><sub>φ</sub>&#124;², in dBi against
   θ and φ. Return the figure, and the lab saves it as `results/patterns.png`.
4. Print the numbers below in `show()`, and give them in the README:
   * The peak directivity, and how far its direction is from straight down
   * The directivity straight down
   * The average directivity around the horizon
   * The smallest θ where the average directivity around the circle is 0 dBi or more. If the ground station is
     higher than this in the drone's frame, the antenna is worse on average than an isotropic one

Test each piece when you have written it. Run the step, look at a few values, and then run its check:

| Piece | Run it | Look at | Check it |
|---|---|---|---|
| `read()` | `--through read` | The first and last `theta` | `--through read_check` |
| `scale()` | `--through scale` | `scale` | `--through scale_check` |
| `show()` | `--through show_pattern` | `results/patterns.png` | Compare it with the plot above |

Each one goes after `python lab_build.py`, or press F5 in VS Code and type the step.
[Run and Debug a Lab](../../getting_started/debug.md) shows how to look at the values.

Next: [the flight and the link](./flight.md).
