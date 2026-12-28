---
title: Spherical Coordinates and Rotations
parent: Demos
grand_parent: Introduction to Wireless
nav_order: 2
---

# Spherical Coordinates and Rotations

Phones turn and base stations tilt. Find a direction as the antenna sees it, and look up the gain there.

[Open in Google Colab](https://colab.research.google.com/github/sdrangan/introwireless/blob/main/demos/rotations/rotations.ipynb){: .btn .btn-purple }
[Read the notebook](./notebook.html){: .btn }
[Source on GitHub](https://github.com/sdrangan/introwireless/blob/main/demos/rotations/rotations.ipynb){: .btn }

This demo goes with [Unit 1](../../units/free-space/).

## What you will do

* Convert between Cartesian and spherical coordinates
* Turn an object with SciPy's `Rotation`, and see why the order matters
* Move a direction between the global frame and the antenna's own frame
* Tilt a base station in Sionna, and find the best tilt
* Turn a phone, and lose the signal to polarization

Only the last two steps need Sionna. To run it on your computer, see
[Set-Up](../../getting_started/setup.html#running-the-demos-on-your-computer).

## Yaw, pitch and roll

<img src="images/turns.png" alt="A phone with no turn, then with a yaw, a pitch and a roll of 40 degrees. With a positive pitch the screen points down." width="760">

The purple face is the screen. A positive pitch points it **down**.

## Two rules to remember

| To go from | to | formula | SciPy |
|---|---|---|---|
| local | global | <i>v</i> = <i>R v</i>′ | `R.apply(v)` |
| global | local | <i>v</i>′ = <i>R</i><sup>T</sup> <i>v</i> | `R.inv().apply(v)` |

## Tilting a base station

In Sionna, set the `orientation` of each device. It works out the directions, the gains and the polarization.

<img src="images/tilt.png" alt="Path gain against the tilt of the base station, with a peak near 13 degrees" width="520">
