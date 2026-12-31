---
title: The Flight and the Link
parent: "Lab 1: A Drone Antenna"
grand_parent: Labs
nav_order: 2
---

# Parts 2 to 4: The Flight and the Link

* [Part 2: The flight path](#part-2-the-flight-path)
* [Part 3: The ground antenna points up](#part-3-the-ground-antenna-points-up)
* [Part 4: The ground antenna tracks the drone](#part-4-the-ground-antenna-tracks-the-drone)

## Part 2: The flight path

The ground station is at the origin. The drone speeds up, passes nearly overhead, turns, flies back and brakes.
The path is given:

```python
self.t, self.pos, self.R_drone = flight()
```

`pos` has the position at each time. `R_drone` is the orientation, a SciPy `Rotation`: `R_drone.apply(v)` takes
vectors from the drone's frame to the global frame.

**Why does it tilt?** A drone's propellers push only along its own <i>z</i> axis. To move sideways it has to
lean. It puts its nose down to speed up, its nose up to brake, and it rolls to turn. The antenna is fixed to the
drone, so it leans too.

You don't have to compute the tilt. If you want to, see R. Mahony, V. Kumar and P. Corke,
"[Multirotor Aerial Vehicles: Modeling, Estimation, and Control of Quadrotor](https://doi.org/10.1109/MRA.2012.2206474),"
*IEEE Robotics & Automation Magazine*, 2012. The code is in `drone.py`.

**What you find.** The distance is the easy part. For the antenna, you also need the direction to the ground
station **as the drone sees it**, as θ and φ in the drone's frame. The
[rotations demo](../../demos/rotations/) does this for a phone. Two questions to settle first:

* Which way does the vector go, from the drone to the ground or from the ground to the drone?
* Which way does the rotation go, from local to global or from global to local?

<img src="images/flight.png" alt="Four plots. From above, the path runs along x just beside the ground station, makes a U-turn at the right, and returns. The distance falls from 258 to 63 meters at 20 seconds, rises to 180 in the turn, falls to 100, and ends at 270. The pitch is positive for most of the flight, with a peak of 27 degrees at the start, and negative while braking. The roll is 25 degrees in the turn. In the drone's frame, θ is 163 degrees at 20 seconds, and falls below 90 at the start, in the turn and at the end." style="width: 900px; max-width: 100%">

The gray line is the drone's own horizon. Below it, the ground station is **above** the drone's horizon, although
it is on the ground. Find the times when this happens, and look at what the drone is doing.

### What to do in Part 2

Write your code in `flightpath.py`: steps 1 and 2 in `direction()`, with the function `local_angles()`, and step 3 in `show()`.

1. Find the distance `dist` between the drone and the ground station at each time.
2. Find the direction from the drone to the ground station in the drone's own frame, `theta_d` and `phi_d`, in
   radians. Use SciPy for the rotation.
3. Plot the path from above. Against time, plot the distance; the drone's yaw, pitch and roll; and `theta_d` and
   `phi_d`. Return the figure, and the lab saves it as `results/flight.png`.
4. In the README, give:
   * The smallest distance, and when it happens
   * The largest angle between the ground station and the drone's own straight down, 180° − θ, and when it happens
   * The drone's pitch and roll at that time

Test it with `python lab_build.py --through direction`, and look at a few values of `theta_d`. Then run `--through direction_check`,
and then `--through show_flight`.

## Part 3: The ground antenna points up

Now put both antennas in Sionna, in an empty scene at 28 GHz. The drone transmits. The ground station receives
with the 3GPP antenna `tr38901`, pointing straight up.

**Net loss** is what the link loses in all, in dB:

<p style="text-align:center">net loss = path loss − <i>G</i><sub>drone</sub> − <i>G</i><sub>ground</sub> + polarization loss</p>

Sionna gives the path gain, which is minus this number. The link works if the net loss is below 115 dB.

* **Set the position and the orientation of the drone at each time.** Sionna wants yaw, pitch and roll in
  **radians**, as plain Python numbers.
* **A positive pitch points down.** An antenna that points up has a pitch of −90°.
* **V and H.** With `polarization="VH"` the ground station has two antennas in the same place, one of each
  polarization. You get the loss of both in one run.

**Compare with isotropic antennas.** That comparison has no polarization loss, so it is the Friis formula. You can
also get it from Sionna's `iso` pattern, if you add the received powers of V and H. One `iso` antenna radiates
equally in all directions, but it still has a polarization.

**Check Sionna with your own gains.** Look up the gain of each antenna toward the other, with the angles from
Part 2. What remains is the polarization loss. If you add the powers of V and H, nothing should remain.

<img src="images/link_up.png" alt="Two plots against time. Above, the net loss: the isotropic curve stays between 97 and 110 dB, below the limit of 115 dB. V and H are better than isotropic near 20 seconds, and far beyond the limit at the start, in the turn and at the end. Below, the gains of the two antennas peak near 7 dBi at 20 seconds and fall to about -13 dBi at the end, and polarization costs between 0 and 13 dB." style="width: 760px; max-width: 100%">

Better antennas gave a worse link for much of the flight. "The drone is far away" is not enough to explain it: the
isotropic curve has the same distance.

### What to do in Part 3

Write your code in `link.py`. First write the simulation, `net_loss()`, and try it with isotropic antennas in
`isotropic()`: you know what the answer should be. Then use the real antennas in `simulate()`, and plot both in
`show_link()`.

1. Find the net loss along the flight with isotropic antennas at both ends, `loss_iso`, and with the real antennas,
   `loss_up`. Give `loss_up` two columns: a V ground antenna, and an H one.
2. Find the gain of each antenna toward the other, in dBi: `gain_drone` and `gain_up`.
3. Plot the net loss against time for isotropic, V and H, with a line at the limit. Below it, plot for V what changes
   the loss: both gains, and the polarization loss. Return the figure, and the lab saves it as `results/link_up.png`.
4. In the README, make a table for isotropic, V and H: the largest net loss, when it happens, and the percent of the
   time that the loss is above the limit.
5. In the README, take the worst time for V:
   * Give the isotropic loss, both gains and the polarization loss at that time
   * Say which antenna costs the most, compared with an isotropic one
6. In the README, say when real antennas are better than isotropic ones, and when they are worse. Say where the drone
   is at those times.

Test it with `python lab_build.py --through isotropic`, and look at your values. Then run `--through isotropic_check`. Do the
same with `simulate` and `simulate_check`, and then run `--through show_up`.

## Part 4: The ground antenna tracks the drone

Turn the ground antenna so that it points at the drone all the time, with no roll. Then repeat Part 3.

You can use Sionna's `look_at`, or find the yaw and the pitch yourself. You need the orientation for your own
gains as well.

**Before you run it:** what should the gain of the ground antenna be along the flight?

<img src="images/link_track.png" alt="The same two plots with tracking. The gain of the ground antenna is a flat line at 8 dBi. The net loss for V is now below the limit for nearly all of the flight, and just beyond it near the end. H still fails near the start, in the turn and near the end." style="width: 760px; max-width: 100%">

The link is much better, and it still fails.

### What to do in Part 4

Write your code in `track()`, in `tracking.py`. It uses your `net_loss()` and `show_link()` from Part 3.

1. Find the net loss in V and H, `loss_track`, and the gain of the ground antenna, `gain_track`.
2. Look at the same two plots as in Part 3. The lab makes them with your `show_link()`, and saves them as
   `results/link_track.png`.
3. In the README, make a table that compares Part 3 with this part, for V and H: the largest net loss, when it
   happens, and the percent of the time above the limit.
4. In the README, give the isotropic loss, both gains and the polarization loss at the worst time for V. Say what
   costs the most now, and what the drone is doing at that time. Do the same for the worst time for H.
5. In the README, recommend **one** more change to the system, and use your numbers to say how many dB it would save
   at the worst time.

Test it with `python lab_build.py --through track`, and look at your values. Then run `--through track_check`, and then
`--through show_track`.

Next: [Check and Submit](./submit.md)
