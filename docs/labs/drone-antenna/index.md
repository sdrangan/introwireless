---
title: "Lab 1: A Drone Antenna"
parent: Labs
grand_parent: Introduction to Wireless
nav_order: 1
has_children: true
has_toc: false
---

# Lab 1: A Drone Antenna

A drone flies past a ground station and sends its video at 28 GHz. The antenna is under the drone and
points down. Where does the link fail, and why?

<img src="images/drone_pattern.png" alt="A drone with four propellers, seen from the front. The antenna pattern is drawn below it as a colored shape: large and red straight down, smaller and green to the sides, and dark blue where it meets the drone. Axes show the inclination θ from straight up, and the azimuth φ around the drone." style="width: 640px; max-width: 100%">

The colored shape is the antenna's pattern. It is strong (red) straight down, and weak (blue) toward the
drone's own horizon. When the drone leans to speed up or to turn, the pattern leans with it.

At 28 GHz the wavelength is about 1 cm, and the path loss between isotropic antennas is high. Antennas with
gain make up for it, but only if they point at each other. In this lab you find out how much of the link depends
on that.

## Learning objectives

1. Import an antenna pattern from an electromagnetic simulator, and compute its directivity
2. Use your own antenna in Sionna
3. Find the direction to the other end of a link in an antenna's own frame, as a drone moves and tilts
4. Simulate the loss along a flight, and check it against the Friis formula
5. Break a loss into its causes: distance, each antenna's gain, and polarization
6. Say where a link fails, why, and what would help most

## The parts

| Part | You make | Page |
|---|---|---|
| 1. Antenna pattern | The directivity in V and in H | [The antenna](./antenna.md) |
| 2. Flight path | The distance, and the direction to the ground station in the drone's frame | [The flight and the link](./flight.md#part-2-the-flight-path) |
| 3. Fixed ground antenna | The loss along the flight, against isotropic antennas | [The flight and the link](./flight.md#part-3-the-ground-antenna-points-up) |
| 4. Tracking ground antenna | The same, with a ground antenna that follows the drone | [The flight and the link](./flight.md#part-4-the-ground-antenna-tracks-the-drone) |

Each part is a question of its own on the
[portal](https://llmgrader-e6o7.onrender.com/c/introwireless). You can get feedback on one before you start the next.

*Planned:* the questions are not on the portal yet. You can start the lab and run its checks now.

## Before you start

* Slides: [Unit 1](../../../units/free-space/)
* Demos: [Antenna Patterns in Sionna](../../demos/antennas/), and
  [Spherical Coordinates and Rotations](../../demos/rotations/). The lab uses the same code.
* [Conventions](../../conventions/): angles, orientation, and the sign of a loss

You need Python on your computer, and no GPU. The program takes less than a minute.

## Doing the lab

You work in your own public GitHub repository. [Doing a Lab](https://sdrangan.github.io/llmgrader/docs/student/lab.html)
explains the steps. In short, in your repository:

```bash
llmgrader_lab start ../introwireless/labs/drone-antenna
```

Write one part in `lab.py`, and check it as often as you like:

```bash
llmgrader_lab check labs/drone-antenna --part 1
```

When you want to keep a run, copy it, then commit and push:

```bash
llmgrader_lab copy_results labs/drone-antenna --part 1
```

| File | What it is |
|---|---|
| `lab.py` | The starting file. You write the parts marked `TODO` |
| `drone.py` | Given: the interpolated antenna for Sionna, and the flight. Use it as it is |
| `uav_patch_bottom.csv.gz`, `DATA.md` | The antenna data, and what its columns mean |
| `RUBRIC.md` | What earns points |
| `README.md` | You write it: the numbers and explanations that each part asks for |

{: .note }
> The checks look at your numbers. The grader also reads your code, looks at your plots and reads your README, and
> only the grader gives points. Open each plot yourself before you submit it.

## Credit

The antenna was simulated by Vasilii Semkin (VTT), who made the data and the picture. They come from this paper:

W. Xia, M. Polese, M. Mezzavilla, G. Loianno, S. Rangan and M. Zorzi,
"[Millimeter Wave Remote UAV Control and Communications for Public Safety Scenarios](https://doi.org/10.1109/SAHCN.2019.8824919),"
*IEEE SECON*, 2019. [Free copy on arXiv](https://arxiv.org/abs/2005.06661).
