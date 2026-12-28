---
title: Reflection from a Metal Plate
parent: Demos
grand_parent: Introduction to Wireless
nav_order: 3
---

# Reflection from a Metal Plate

A large metal plate is a mirror. A small one is a radar target. Grow a plate, and see one turn into the other.

[Open in Google Colab](https://colab.research.google.com/github/sdrangan/introwireless/blob/main/demos/reflection/metal_plate.ipynb){: .btn .btn-purple }
[Read the notebook](./notebook.html){: .btn }
[Source on GitHub](https://github.com/sdrangan/introwireless/blob/main/demos/reflection/metal_plate.ipynb){: .btn }

This demo goes with [Unit 3](../../units/multipath/).

## What you will do

* Compute the path gain of a mirror, and of a small plate with the radar equation
* Cut a plate of any size into tiles, and add their reflections with their phases
* Find the area where one answer turns into the other
* Explain the ripples with Fresnel zones
* Find how far the reflection spreads in delay and in angle
* Compare with a ray tracer, Sionna RT

Only the last step needs Sionna. To run it on your computer, see
[Set-Up](../../getting_started/setup.html#running-the-demos-on-your-computer).

## Two answers, and the switch between them

The plate has area <i>A</i>. It is <i>r</i><sub>1</sub> from the transmitter and <i>r</i><sub>2</sub> from the receiver, and both
antennas are isotropic.

| Plate | Path gain |
|---|---|
| Large: a mirror | (λ / 4π(<i>r</i><sub>1</sub> + <i>r</i><sub>2</sub>))² |
| Small: a radar target | (<i>A</i> / 4π<i>r</i><sub>1</sub><i>r</i><sub>2</sub>)² |

They are equal at <i>A<sub>c</sub></i> = λ<i>r</i><sub>1</sub><i>r</i><sub>2</sub> / (<i>r</i><sub>1</sub> + <i>r</i><sub>2</sub>). At 28 GHz,
with 5 m on each side, that is a square of 16 cm.

<img src="images/growing_plate.png" alt="Path gain against the area of the plate. It follows the radar equation up to the crossover area, rises about 5 dB above the mirror, then ripples and settles at the mirror's value." width="640">

A plate of the right size beats an infinite one, by about 5 dB.

## Why it ripples

<img src="images/fresnel_zones.png" alt="Left: rings on the plate that add to the total and take away from it, in turn. The best plate just covers the first ring. Right: the total in the complex plane, which starts in a straight line and spirals in to the mirror's value." width="760">

The first Fresnel zone adds to the signal, and the second takes some of it away.

## One path, or many?

A large plate acts as a mirror and four weak edges.

<img src="images/windows.png" alt="Left: the delay window against the area of the plate. The 99% window grows to about 180 picoseconds at 40 times the crossover area, then drops to zero. Right: the angular window grows to about 6 degrees and drops at the same area. Windows of 95% and 99.9% drop earlier and later." width="760">

The window holds a given share of the power. As the plate grows, the edges move out, so the window grows. But they also get weaker, and
once they hold less than 1% of the power, the 99% window drops to zero. At 28 GHz and 5 m, it is never more than about 180 ps, or
6 degrees to each side.
