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

Each part is worth 10 points. The lab is one question on the
[portal](https://llmgrader-e6o7.onrender.com/c/introwireless), so you submit once. These pages say what to do,
and [Check and Submit](./submit.md) shows how to submit it.

## Before you start

* Slides: [Unit 1](../../../units/free-space/)
* Demos: [Antenna Patterns in Sionna](../../demos/antennas/), and
  [Spherical Coordinates and Rotations](../../demos/rotations/). The lab uses the same code.
* [Conventions](../../conventions/): angles, orientation, and the sign of a loss

You need Python on your computer, and no GPU. The whole lab runs in less than a minute.

The lab runs in steps, which need version 0.11.1 or later of LLM Grader's tool. To update it, run
`pip install --upgrade llmgrader-lab`.

## Doing the lab

We recommend [VS Code on your computer](../../getting_started/questions.md#labs), with or without an AI agent, since you
write the code yourself.

1. **Set up your repos,** if you have not yet. [Set Up Your Repositories](../../getting_started/repo.md) shows how to put
   your work repo, `introwireless-work`, next to the course repo, `introwireless`.

2. **Go to the top of your work repo,** with your virtual environment active.

3. **Copy the starting files:**

   ```bash
   llmgrader_work start ../introwireless/labs/drone-antenna
   ```

   They are now in `introwireless-work/labs/drone-antenna`, listed below. If the command does not find the lab, run
   `git pull` in the course repo first. If `llmgrader_work` is not found, see
   [If something goes wrong](./submit.md#if-something-goes-wrong).

4. **Go to the lab's folder, and look at the steps:**

   ```bash
   cd labs/drone-antenna
   python lab_build.py --list
   ```

   You do the lines marked `YOU`. The lab runs the others: your code, and a check of what it found.
   [Run and Debug a Lab](../../getting_started/debug.md) explains the steps, the checks and the marks.

5. **Write a piece, and run it.** For `read()`, that is the step `read`:

   ```bash
   python lab_build.py --through read
   ```

   `[ran]` says only that your code ran. The numbers can still be wrong, so look at a few of them: print them, or
   [stop in your code with F5](../../getting_started/debug.md#stop-and-look-at-your-variables) in VS Code.

6. **Then run its check,** the step with `_check` in its name:

   ```bash
   python lab_build.py --through read_check
   ```

   `[ok]` says that a result looks right. `[FIX]` says that it is wrong, and what to look at. `[TODO]` is a piece that you have not written, and a step
   that needs it waits. `Next` says what to do now. Without `--through`, all of the steps run.

7. **[Check and submit](./submit.md)** when you are done, or to get feedback on one part. Go back to the top of
   your work repo for that, with `cd ../..`.

You can do the parts in another way too: read all of the files first, or try a few lines in a notebook and move them
into the files when they work. What you submit is the four files that you wrote.

**To look at a variable after a run,** use `load` in Python, in the lab's folder:

```python
from llmgrader_lab.steps import load
load("read")["E_theta"].shape
```

[Do a Lab in Steps](https://sdrangan.github.io/llmgrader/docs/student/labsteps.html) has more about the steps.

| File | What it is |
|---|---|
| `antenna.py` | Part 1. In this file and the next three, you write the parts marked `TODO` |
| `flightpath.py` | Part 2 |
| `link.py` | Part 3. Part 4 uses its simulation and its plot again |
| `tracking.py` | Part 4 |
| `lab_build.py`, `checks.py` | Given: the steps, and the checks between them. Do not change them |
| `drone.py` | Given: the interpolated antenna for Sionna, and the flight. Use it as it is |
| `uav_patch_bottom.csv.gz`, `DATA.md` | The antenna data, and what its columns mean |
| `RUBRIC.md` | The points for each part, and the commands |
| `questions.html` | The question, to read in your browser |
| `responses.xml` | Tells the grader that this folder is your answer. You do not need to change it |
| `README.md` | You write it: the numbers and tables that each part asks for, in a section for each part |

{: .note }
> The checks look at your numbers. The grader also reads your code, looks at your plots and reads your README, and
> only the grader gives points. Open each plot yourself before you submit it.

## Credit

The antenna was simulated by Vasilii Semkin (VTT), who made the data and the picture. They come from this paper:

W. Xia, M. Polese, M. Mezzavilla, G. Loianno, S. Rangan and M. Zorzi,
"[Millimeter Wave Remote UAV Control and Communications for Public Safety Scenarios](https://doi.org/10.1109/SAHCN.2019.8824919),"
*IEEE SECON*, 2019. [Free copy on arXiv](https://arxiv.org/abs/2005.06661).
