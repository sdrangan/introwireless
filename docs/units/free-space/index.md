---
title: "Unit 1: Free Space Propagation"
parent: Units
grand_parent: Introduction to Wireless
nav_order: 1
---

# Unit 1: Free Space Propagation

How a signal gets from one antenna to another with nothing in the way.

## Objectives

1. Compute reflected, transferred and consumed power from S-parameters
2. Describe a plane wave: direction, wavenumber, frequency, polarization
3. Identify the bands and power levels of common wireless products
4. Calculate power and gain in dB, dBm and dBi
5. Convert to and from spherical coordinates, and integrate over solid angle
6. Compute the power radiated into an angular region
7. Compute and plot directivity, gain and efficiency in Sionna
8. Derive the Friis formula, and use it to compute path loss
9. Find an antenna's gain in any orientation, with rotation matrices

## Slides

[Open the slides](../../../units/free-space/).

## Demos

* [Antenna Patterns in Sionna](../../demos/antennas/): make an antenna, place a base station and a phone, and turn the phone.
* [Spherical Coordinates and Rotations](../../demos/rotations/): find a direction as the antenna sees it, and tilt a base station.

## Problems

The problems are on the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless), under **Unit 1: Free Space
Propagation**. These three are required:

* **Power in a beam**
* **Pattern from fields**
* **Complex gain of a link**

The others are practice. Answer on the page, or
[in your own repository](../../getting_started/questions.md#in-your-repository-with-an-agent).

## Lab

[Lab 1: A Drone Antenna](../../labs/drone-antenna/): import an antenna pattern simulated in HFSS into Sionna, and find where the link to a drone fails, and why.
