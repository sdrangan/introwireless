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
* Turn an object with yaw, pitch and roll, and see why the order matters
* Move a direction between the global frame and the antenna's own frame
* Find the best tilt for a base station
* Predict the path gain at any orientation, and check it against Sionna

Only the last step needs Sionna. To run it on your computer, see
[Antenna Patterns in Sionna](../antennas/#running-it).

## Yaw, pitch and roll

<img src="images/turns.png" alt="A phone with no turn, then with a yaw, a pitch and a roll of 40 degrees. With a positive pitch the screen points down." width="760">

The purple face is the screen. A positive pitch points it **down**.

## Two rules to remember

| To go from | to | use |
|---|---|---|
| local | global | <i>v</i> = <i>R v</i>′ |
| global | local | <i>v</i>′ = <i>R</i><sup>T</sup> <i>v</i> |

## Tilting a base station

<img src="images/tilt.png" alt="Gain toward the phone against the tilt of the base station, with a peak at 13 degrees" width="520">
