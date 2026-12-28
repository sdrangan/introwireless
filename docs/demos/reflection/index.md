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
* Find the rms delay spread and angular spread of the reflection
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

<img src="images/spreads.png" alt="Left: the rms delay spread is near zero for a small plate, and grows past the crossover area to about 50 picoseconds. Right: the rms angular spread rises past the crossover area and levels off at 0.6 degrees. Both follow the model of a mirror and four edges." width="760">

The edges get weaker as the plate grows, but also later and further to the side. So the spreads do not return to zero. They stay
tiny: tens of picoseconds, and less than a degree.
