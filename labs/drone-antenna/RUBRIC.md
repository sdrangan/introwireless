# Lab 1: A Drone Antenna

> This file was made from the lab's rubric, so that your own AI assistant can check
> your work and estimate your score. **An estimate is not a grade.** Only the
> score from the course portal counts.

## How to do this lab, and submit it

1. Copy this folder into a **public GitHub repository of your own**. In that repository, `llmgrader_lab start ../introwireless/labs/drone-antenna` does it.
2. Do the work there. These files must be at these paths, capitals included:
   - `README.md` (`readme`): The numbers, tables and explanations that each part asks for
   - `lab.py` or `lab.ipynb` (`code`): All of the code
   - `results_final/patterns.png` (`patterns`): Directivity in V and in H
   - `results_final/flight.png` (`flight`): The path, the distance, the orientation, and the angles
   - `results_final/link_up.png` (`link-up`): Net loss against time, and what changes it
   - `results_final/link_track.png` (`link-track`): Net loss against time, and what changes it
3. Your code writes its files to `results/`, which Git ignores. `llmgrader_lab check labs/drone-antenna` runs the lab's checks on your code, and says what to fix.
4. `llmgrader_lab copy_results labs/drone-antenna` copies that run to `results_final/`, which is graded. Do it again after any change to your code.
5. Commit and push. Then `llmgrader_lab check labs/drone-antenna --submit` says whether all is there, and prints the link to your folder.
6. Paste the link to your folder on GitHub into the part's page on [the portal](https://llmgrader-e6o7.onrender.com/c/introwireless/q/drone-antenna/antenna-pattern), and press Grade.

**You can do one part at a time.** Add its number or name to a command:

- `--part 1`, or `--part antenna-pattern`: Antenna pattern
- `--part 2`, or `--part flight-path`: Flight path
- `--part 3`, or `--part fixed-ground-antenna`: Fixed ground antenna
- `--part 4`, or `--part tracking-ground-antenna`: Tracking ground antenna

Get the commands with `pip install llmgrader-lab`. They expect the course repository to be cloned beside yours.

A notebook is graded without its saved outputs, so save its plots as the files listed.

## Antenna pattern

<p>Import an antenna that was simulated in HFSS: a 28 GHz patch under a drone, pointing down. The <a href="https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/antenna.html">lab's page</a> has the background and the plot to expect.</p>
<p>The data was made by Vasilii Semkin (VTT) for W. Xia et al., "Millimeter Wave Remote UAV Control and Communications for Public Safety Scenarios," IEEE SECON, 2019. <code>DATA.md</code> describes the file.</p>
<ol>
    <li>Read the file into tables of 91 inclinations by 180 azimuths. Keep the angles in <code>theta</code> and <code>phi</code>, in radians. In the file, an elevation of +90 is <b>straight down</b>, which is \(\theta = 180^\circ\). Azimuth 360 repeats azimuth 0, so leave it out.</li>
    <li>Scale the fields, so that \(|C_\theta|^2 + |C_\varphi|^2\) is the directivity in linear scale. Keep them in <code>C_theta</code> (V) and <code>C_phi</code> (H).</li>
    <li>Plot the directivity in V and in H, \(|C_\theta|^2\) and \(|C_\varphi|^2\), in dBi against \(\theta\) and \(\varphi\).</li>
    <li>In the README, give the peak directivity and how far its direction is from straight down, the directivity straight down, and the average directivity around the horizon. Then say in one or two sentences where the ground station should <b>not</b> be, as seen from the drone, and use your numbers to say why.</li>
</ol>

### Points

- All: 10

### Checks

These run on your computer, from `checks.py`. They are evidence for the grader, and give no points by themselves. `[check: name]` in the rubric is one of them.

- `grid`: The tables are 91 by 180
- `angles`: The angles are in radians and cover the sphere
- `average-one`: The directivity has an average of 1 over the sphere
- `points-down`: The antenna points down
- `h-and-v`: V and H fit together

### Rubric

`[student file: name]` is the file with that name in the list above. `[document: name]` is one of the instructor's, listed below.

- **The fields are divided by the square root of the average intensity over the sphere, with the weight sin θ** (+4 points)

  Judge [student file: code].
  - 4 points: the average intensity is weighted by sin θ (or cos of the elevation), it uses both field parts, and the fields are divided by its square root.
  - 2 points: one of these is wrong, such as a plain average with no weight, or a field divided by the average and not its square root.
  - 0 points: two or more are wrong, or the fields are scaled by their peak.
  - Also right: an integral by any rule, such as the trapezoid.
  - [check: average-one] is evidence, but the code decides.

- **Straight down is θ = 180°, V is C_theta and H is C_phi** (+1 point)

  Judge [student file: code].
  - 1 point: θ is the file's elevation plus 90 degrees, TotV becomes C_theta, and TotH becomes C_phi, both with their signs as they are.
  - 0 points: the antenna is upside down, V and H are exchanged, or a sign or a conjugate is added.
  - [check: points-down] and [check: h-and-v] are evidence, but the code decides.

- **Two plots, V and H, in dBi with labeled axes, both strong toward straight down** (+3 points)

  Judge [student file: patterns], and not what the code should draw. Compare it with [document: ref-patterns].
  - 3 points: V and H are shown apart, each is named, the angles and the dBi scale are labeled, and both patterns look like the reference: strong below the horizon, and weak above it.
  - 2 points: the patterns are right, but one name or one label is missing.
  - 1 point: only one polarization is shown, or only their sum, or more than one label is missing.
  - 0 points: the patterns do not look like the reference, or the file is missing.
  - Not judged: colors, color limits, which way an axis goes if it is labeled, and polar plots or cuts in place of maps, if they show V and H all the way from up to down.
  - This comes before the points above: a wrong scale factor or an upside-down antenna in the code loses its points there. Take nothing off here if the plot shows what that code computes.

- **The README gives the directivity numbers, and says that the antenna is weak near the horizon and above** (+2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 2 points: it gives all four numbers (the peak, its angle from straight down, straight down, the horizon), and says that the ground station should not be near the drone's horizon or above it, with a number as the reason.
  - 1 point: the numbers or the conclusion, but not both.
  - 0 points: neither.
  - Numbers that follow from a mistake in the code already lost points there, and count as given here.

## Flight path

<p>The drone flies past a ground station at the origin, turns, and comes back. The function <code>flight()</code> in <code>drone.py</code> gives the times <code>t</code>, the positions <code>pos</code>, and the drone's orientation <code>R_drone</code>, a SciPy <code>Rotation</code>. The drone leans to speed up, to turn and to brake, and its antenna leans with it. The <a href="https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/flight.html">lab's page</a> has the plots to expect.</p>
<ol>
    <li>Find the distance <code>dist</code> between the drone and the ground station at each time.</li>
    <li>Find the direction from the drone to the ground station <b>in the drone's own frame</b>, as angles <code>theta_d</code> and <code>phi_d</code> in radians. Use SciPy for the rotation.</li>
    <li>Plot the path from above, and plot against time: the distance; the drone's yaw, pitch and roll; and <code>theta_d</code> and <code>phi_d</code>.</li>
    <li>In the README, give the smallest distance and when it happens. Give the largest angle between the ground station and the drone's own straight down, \(180^\circ - \theta\), and when it happens. Say what the drone is doing then, and why that makes the angle large. Is the ground station above or below the drone's horizon at that time?</li>
</ol>

### Points

- All: 10

### Checks

These run on your computer, from `checks.py`. They are evidence for the grader, and give no points by themselves. `[check: name]` in the rubric is one of them.

- `one-per-time`: There is one distance and one direction for each time
- `distance`: The distances match the positions
- `in-range`: The angles are in radians
- `to-the-ground`: The angles point from the drone to the ground station

### Rubric

`[student file: name]` is the file with that name in the list above. `[document: name]` is one of the instructor's, listed below.

- **The distance is the length of the vector from the ground station to the drone, altitude included** (+1 point)

  Judge [student file: code].
  - 1 point: it uses all three coordinates.
  - 0 points: the altitude is left out, or it is another distance.

- **The direction from the drone to the ground is turned into the drone's frame with the inverse rotation** (+4 points)

  Judge [student file: code].
  - 4 points: the vector goes from the drone to the ground station, the inverse of the drone's rotation is applied, and θ and φ come from the result, with a four-quadrant arctangent for φ.
  - 2 points: exactly one of these is wrong, such as the opposite vector, the rotation in place of its inverse, or arctan(y/x).
  - 0 points: two or more are wrong, or the drone's orientation is not used.
  - [check: to-the-ground] is evidence, but the code decides.

- **The path, the distance, the orientation and the local angles are plotted, with labeled axes** (+2 points)

  Judge [student file: flight], and not what the code should draw. Compare it with [document: ref-flight].
  - 2 points: all four are there, with units and names, and look like the reference.
  - 1 point: one is missing or wrong, or labels are missing.
  - 0 points: two or more are missing or wrong, or the file is missing.
  - Not judged: colors, a 3D path in place of one from above, yaw or φ shown with a jump of 360 degrees, or the angle from straight down in place of θ.
  - This comes before the points above: angles that the code computes wrong lose their points there. Take nothing off here if the plot shows what that code computes.

- **The README gives the closest point and the largest angle, and explains the largest angle by the drone's tilt** (+3 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: the smallest distance and its time.
  - 1 point: the largest angle and its time, and that the ground station is then above the drone's horizon.
  - 1 point: it says that the drone is speeding up with its nose down, and that this tips its antenna away from the station. Saying only that the drone is far away earns nothing here.
  - Numbers that follow from a mistake in the code already lost points there. Judge the explanation against the student's own time.

## Fixed ground antenna

<p>Now simulate the link in Sionna, at 28 GHz in an empty scene, and find where it fails. The drone transmits with your antenna, and leans as in part 2. The ground station receives with Sionna's <code>tr38901</code> antenna, which points <b>straight up</b>: yaw 0, pitch −90 degrees, roll 0. The <a href="https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/flight.html">lab's page</a> has the plots to expect.</p>
<p>The <b>net loss</b> is the path loss minus the gains of both antennas, plus any polarization loss: \(-10\log_{10}(P_r/P_t)\), a positive number. The link works if it is below 115 dB.</p>
<ol>
    <li>Find the net loss along the flight with isotropic antennas at both ends, <code>loss_iso</code>, and with the real antennas, <code>loss_up</code>. Give <code>loss_up</code> two columns: a V ground antenna, and an H one. <code>loss_iso</code> is for comparison and has <b>no polarization loss</b>: use the Friis formula, or Sionna's <code>iso</code> pattern with the received powers of V and H added. One <code>iso</code> antenna in Sionna still has a polarization.</li>
    <li>Find the gain of each antenna toward the other, in dBi: <code>gain_drone</code> and <code>gain_up</code>.</li>
    <li>Plot the net loss against time for isotropic, V and H, with a line at the limit. Below it, plot for V what changes the loss: both gains, and the polarization loss, which is what remains.</li>
    <li>In the README, make a table for isotropic, V and H: the largest net loss, when it happens, and the percent of the time that the loss is above the limit.</li>
    <li>In the README, take the worst time for V. Give the isotropic loss, both gains and the polarization loss at that time, and say which antenna costs the most compared with isotropic. Then say when real antennas are better than isotropic ones, and when they are worse.</li>
</ol>

### Points

- All: 10

### Checks

These run on your computer, from `checks.py`. They are evidence for the grader, and give no points by themselves. `[check: name]` in the rubric is one of them.

- `one-per-time`: There is one loss and one gain for each time
- `friis`: Isotropic antennas match the Friis formula
- `points-up`: The ground antenna points up
- `v-and-h`: V and H are two different results
- `sionna-and-gains`: Sionna's loss matches your own gains

### Rubric

`[student file: name]` is the file with that name in the list above. `[document: name]` is one of the instructor's, listed below.

- **The Sionna simulation has the right frequency, positions, orientations and polarizations** (+4 points)

  Judge [student file: code].
  - 4 points: the frequency is 28 GHz; the position and the full orientation of the drone (yaw, pitch and roll, in radians) are set at each time; the ground antenna is tr38901 with a pitch of −90 degrees; V and H are both simulated; and the net loss comes from the received power.
  - 2 points: exactly one of these is wrong or missing.
  - 0 points: two or more are wrong or missing, or the loss with real antennas is not from Sionna.
  - Also right: look_at toward a point above the ground station, two simulations in place of a VH array, the drone as the receiver, and the Friis formula for loss_iso.
  - [check: friis], [check: points-up], [check: v-and-h] and [check: sionna-and-gains] are evidence, but the code decides.

- **The plots show the net loss for isotropic, V and H with the limit, and the gains and polarization loss below** (+2 points)

  Judge [student file: link-up], and not what the code should draw. Compare it with [document: ref-up].
  - 2 points: both plots are there with units and names, and all curves look like the reference.
  - 1 point: one curve is missing or wrong, or the limit or some labels are missing.
  - 0 points: more is missing or wrong, V and H are the same curve, or the file is missing.
  - Not judged: colors, which way the loss axis goes, and the polarization loss as a positive or a negative number.
  - This comes before the points above: a loss or a gain that the code computes wrong loses its points there. Take nothing off here if the plot shows what that code computes. But V and H as the same curve earns 0 points here, whatever the reason.

- **The README has the table: largest net loss, its time, and the percent of the time above the limit** (+2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 2 points: all three numbers for isotropic, V and H, and they agree with [student file: link-up].
  - 1 point: one row or one column is missing, or does not agree with the plot.
  - 0 points: more is missing, or there is no table or list.
  - If the plot is wrong or is another plot, it lost its points there. Then compare the numbers with what the code computes, and take nothing off here for the plot.

- **The README breaks down the worst time into its four numbers, names the ground antenna, and says when real antennas help** (+2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: the isotropic loss, both gains and the polarization loss at the worst time for V, and the antenna that costs the most by those numbers.
  - 1 point: it says that real antennas are better than isotropic ones when the drone is high in the sky, near the station, and worse when it is far away and low.
  - Naming only the distance as the cause earns nothing: the isotropic curve has the same distance.

## Tracking ground antenna

<p>Repeat part 3 with a ground antenna that <b>tracks the drone</b>: at each time it points straight at the drone, with no roll. Everything else stays the same. The <a href="https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/flight.html">lab's page</a> has the plots to expect.</p>
<ol>
    <li>Find the net loss in V and H, <code>loss_track</code>, and the gain of the ground antenna, <code>gain_track</code>.</li>
    <li>Make the same two plots as in part 3.</li>
    <li>In the README, make a table that compares part 3 with this part, for V and H: the largest net loss, when it happens, and the percent of the time above the limit.</li>
    <li>In the README, give the isotropic loss, both gains and the polarization loss at the worst time for V. Say what costs the most now, and what the drone is doing at that time. Then do the same for the worst time for H.</li>
    <li>In the README, recommend <b>one</b> more change to the system, and use your numbers to say how much it would help at the worst time.</li>
</ol>

### Points

- All: 10

### Checks

These run on your computer, from `checks.py`. They are evidence for the grader, and give no points by themselves. `[check: name]` in the rubric is one of them.

- `one-per-time`: There is one loss and one gain for each time
- `on-target`: The ground antenna points at the drone
- `v-and-h`: V and H are two different results
- `sionna-and-gains`: Sionna's loss matches your own gains

### Rubric

`[student file: name]` is the file with that name in the list above. `[document: name]` is one of the instructor's, listed below.

- **At each time, the ground antenna points at the drone, in Sionna and in the gains** (+3 points)

  Judge [student file: code].
  - 3 points: the orientation is found again at each time from the drone's position, by look_at or by angles with the right signs, and the same orientation is used in Sionna and for gain_track.
  - 2 points: it is right in Sionna, but gain_track is missing or uses another orientation.
  - 1 point: it points toward the drone with one mistake, such as the sign of the pitch.
  - 0 points: the orientation does not change along the flight.
  - Also right: a constant gain_track equal to the antenna's peak gain, with the reason in a comment or in the README.
  - [check: on-target], [check: v-and-h] and [check: sionna-and-gains] are evidence, but the code decides.
  - A mistake that is the same as in part 3 lost its points there, and not here again.

- **The plots show the net loss for isotropic, V and H with the limit, and a constant ground gain below** (+2 points)

  Judge [student file: link-track], and not what the code should draw. Compare it with [document: ref-track].
  - 2 points: both plots are there with units and names, all curves look like the reference, and the gain of the ground antenna is constant.
  - 1 point: one curve is missing or wrong, or the limit or some labels are missing.
  - 0 points: more is missing or wrong, it is the plot of part 3, or the file is missing.
  - Not judged: colors, which way the loss axis goes, and the polarization loss as a positive or a negative number.
  - This comes before the points above: a loss or a gain that the code computes wrong loses its points there. Take nothing off here if the plot shows what that code computes. The plot of part 3 earns 0 points here.

- **The README compares the two ground antennas: largest net loss, its time, and time above the limit, in V and H** (+1 point)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: all numbers are there, and those for tracking agree with [student file: link-track], with at most one that does not.
  - 0 points: a number is missing, or two or more do not agree.
  - If the plot is wrong or is another plot, it lost its points there. Then compare the numbers with what the code computes, and take nothing off here for the plot.

- **The README breaks down the worst times: the drone's antenna and its tilt for V, and polarization for H** (+2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: for V, it gives the four numbers, and says that the drone's antenna costs the most, because the drone tilts while it brakes.
  - 1 point: for H, it gives the four numbers, and says that polarization costs the most.

- **The README recommends one change, and uses the student's numbers to say how much it helps** (+2 points)

  Judge [student file: readme].
  - 2 points: the change acts on a cause that the numbers show, such as the drone's antenna, its tilt or polarization, and the benefit is a number of dB that follows from them.
  - 1 point: the change acts on such a cause, but its benefit has no number, or a number that does not follow.
  - 0 points: no change, or one that does not act on a cause, such as pointing the ground antenna better.
  - More transmit power, or a larger ground antenna, earns 1 point if it says how many dB it adds, and 0 points if not. It adds dB, but acts on no cause.
  - Any sensible change is fine. It does not have to be one from [document: ref-results], and it does not have to be simulated.

## The instructor's files

- `ref-patterns`: Directivity of the drone's antenna in V and H, against inclination and azimuth. Both are strong below the horizon. See [docs/labs/drone-antenna/images/patterns.png](https://github.com/sdrangan/introwireless/blob/HEAD/docs/labs/drone-antenna/images/patterns.png).
- `ref-flight`: The path from above, the distance, the drone's yaw, pitch and roll, and the ground station's direction in the drone's frame. See [docs/labs/drone-antenna/images/flight.png](https://github.com/sdrangan/introwireless/blob/HEAD/docs/labs/drone-antenna/images/flight.png).
- `ref-up`: Net loss with the ground antenna pointing up, and the gains and polarization loss behind it. See [docs/labs/drone-antenna/images/link_up.png](https://github.com/sdrangan/introwireless/blob/HEAD/docs/labs/drone-antenna/images/link_up.png).
- `ref-track`: Net loss with the ground antenna tracking the drone, and the gains and polarization loss behind it. See [docs/labs/drone-antenna/images/link_track.png](https://github.com/sdrangan/introwireless/blob/HEAD/docs/labs/drone-antenna/images/link_track.png).
- `ref-results`: Expected numbers with ranges, and common mistakes. Only the portal's grader has it.
