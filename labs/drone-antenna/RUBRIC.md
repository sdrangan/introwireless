# Lab 1: A Drone Antenna

> This file was made from the lab's rubric, so that your own AI assistant can check
> your work and estimate your score. **An estimate is not a grade.** Only the
> score from the course portal counts.

## How to do this lab, and submit it

1. `llmgrader_lab start ../introwireless/labs/drone-antenna` copies this folder into yours. Copying it by hand is fine too.
2. Do the work there. These files must be at these paths, capitals included:
   - `README.md` (`readme`): The numbers, tables and explanations that each part asks for
   - `lab.py` or `lab.ipynb` (`code`): All of the code
   - `results_final/patterns.png` (`patterns`): Directivity in V and in H (part 1)
   - `results_final/flight.png` (`flight`): The path, the distance, the orientation, and the angles (part 2)
   - `results_final/link_up.png` (`link-up`): Net loss against time, and what changes it (part 3)
   - `results_final/link_track.png` (`link-track`): Net loss against time, and what changes it (part 4)
3. Your code writes its files to `results/`. `llmgrader_lab check labs/drone-antenna` runs the lab's checks on your code, and says what to fix.
4. `llmgrader_lab copy_results labs/drone-antenna` copies that run to `results_final/`, which is graded. Do it again after any change to your code.
5. `llmgrader_lab check labs/drone-antenna --submit` says whether all is there, and how to submit it.
6. Submit it on [the portal](https://llmgrader-e6o7.onrender.com/c/introwireless/q/drone-antenna/drone-antenna), in the way that you choose there:
   - **GitHub link:** commit and push to a **public GitHub repository of your own**, and paste the link to the folder there.
   - **Private GitHub:** commit and push to a **private GitHub repository of your own**, and paste the link to the folder there. The portal needs a token for that repository, which you save once in File > Preferences: see [Private Repositories](https://sdrangan.github.io/llmgrader/docs/student/private.html). Never put the token in a file, or give it to an AI assistant.
   - **Folder:** choose this folder. Only the files that the portal needs are sent.
   - **Zip file:** make a zip of this folder, and choose it.

Then press Grade. **After any change, submit it again:** choose the folder or the zip again, or push, and press Grade again.

**You can check one part at a time.** Add `--part 1` to a command. The parts are 1, 2, 3, 4. On the portal, choose one part in the Part menu for early feedback, and All for the final grade.

Get the commands with `pip install llmgrader-lab`. They expect the course repository to be beside your folder.

A notebook is graded without its saved outputs, so save its plots as the files listed.

## Drone antenna

<p>A drone sends its video to a ground station at 28 GHz. Import its antenna from an electromagnetic simulator, fly it past the station in Sionna, and find where the link fails.</p>
<p><b>The <a href="https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/">lab's page</a> has the instructions</b>, and the plots to expect.</p>
<ol>
    <li><b>The antenna pattern:</b> the directivity in V and in H</li>
    <li><b>The flight path:</b> the distance, and the direction to the ground station in the drone's own frame</li>
    <li><b>The ground antenna points up:</b> the net loss along the flight, against isotropic antennas</li>
    <li><b>The ground antenna tracks the drone:</b> the same, and what to change next</li>
</ol>
<p>Submit the lab's folder once for all four parts: as a link to GitHub, or from your computer. To get feedback before you finish, choose one part in the menu.</p>

### Points

- Part (1): 10
- Part (2): 10
- Part (3): 10
- Part (4): 10

### Checks

These run on your computer, from `checks.py`. They are evidence for the grader, and give no points by themselves. `[check: name]` in the rubric is one of them.

- `part1-grid`: The tables are 91 by 180 (part 1)
- `part1-angles`: The angles are in radians and cover the sphere (part 1)
- `part1-average-one`: The directivity has an average of 1 over the sphere (part 1)
- `part1-points-down`: The antenna points down (part 1)
- `part1-h-and-v`: V and H fit together (part 1)
- `part2-one-per-time`: There is one distance and one direction for each time (part 2)
- `part2-distance`: The distances match the positions (part 2)
- `part2-in-range`: The angles are in radians (part 2)
- `part2-to-the-ground`: The angles point from the drone to the ground station (part 2)
- `part3-one-per-time`: There is one loss and one gain for each time (part 3)
- `part3-friis`: Isotropic antennas match the Friis formula (part 3)
- `part3-points-up`: The ground antenna points up (part 3)
- `part3-v-and-h`: V and H are two different results (part 3)
- `part3-sionna-and-gains`: Sionna's loss matches your own gains (part 3)
- `part4-one-per-time`: There is one loss and one gain for each time (part 4)
- `part4-on-target`: The ground antenna points at the drone (part 4)
- `part4-v-and-h`: V and H are two different results (part 4)
- `part4-sionna-and-gains`: Sionna's loss matches your own gains (part 4)

### Rubric

`[student file: name]` is the file with that name in the list above. `[document: name]` is one of the instructor's, listed below.

- **The fields are divided by the square root of the average intensity over the sphere, with the weight sin θ** (part (1), +4 points)

  Judge [student file: code].
  - 4 points: the average intensity is weighted by sin θ (or cos of the elevation), it uses both field parts, and the fields are divided by its square root.
  - 2 points: one of these is wrong, such as a plain average with no weight, or a field divided by the average and not its square root.
  - 0 points: two or more are wrong, or the fields are scaled by their peak.
  - Also right: an integral by any rule, such as the trapezoid.
  - [check: part1-average-one] is evidence, but the code decides.

- **Straight down is θ = 180°, V is C_theta and H is C_phi** (part (1), +1 point)

  Judge [student file: code].
  - 1 point: θ is the file's elevation plus 90 degrees, TotV becomes C_theta, and TotH becomes C_phi, both with their signs as they are.
  - 0 points: the antenna is upside down, V and H are exchanged, or a sign or a conjugate is added.
  - [check: part1-points-down] and [check: part1-h-and-v] are evidence, but the code decides.

- **Two plots, V and H, in dBi with labeled axes, both strong toward straight down** (part (1), +3 points)

  Judge [student file: patterns], and not what the code should draw. Compare it with [document: ref-patterns].
  - 3 points: V and H are shown apart, each is named, the angles and the dBi scale are labeled, and both patterns look like the reference: strong below the horizon, and weak above it.
  - 2 points: the patterns are right, but one name or one label is missing.
  - 1 point: only one polarization is shown, or only their sum, or more than one label is missing.
  - 0 points: the patterns do not look like the reference, or the file is missing.
  - Not judged: colors, color limits, which way an axis goes if it is labeled, and polar plots or cuts in place of maps, if they show V and H all the way from up to down.
  - This comes before the points above: a wrong scale factor or an upside-down antenna in the code loses its points there. Take nothing off here if the plot shows what that code computes.

- **The README gives the four directivity numbers, and the inclination where the average reaches 0 dBi** (part (1), +2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: all four numbers: the peak, its angle from straight down, straight down, and the average around the horizon.
  - 1 point: the inclination θ where the average around the circle first reaches 0 dBi, in degrees. An average of the dB values is also right.
  - Numbers that follow from a wrong scale factor already lost points in the code, and count as given here.
  - Numbers from an upside-down antenna earn nothing here: the instructions say that it points down, and show the plot.

- **The distance is the length of the vector from the ground station to the drone, altitude included** (part (2), +1 point)

  Judge [student file: code].
  - 1 point: it uses all three coordinates.
  - 0 points: the altitude is left out, or it is another distance.

- **The direction from the drone to the ground is turned into the drone's frame with the inverse rotation** (part (2), +4 points)

  Judge [student file: code].
  - 4 points: the vector goes from the drone to the ground station, the inverse of the drone's rotation is applied, and θ and φ come from the result, with a four-quadrant arctangent for φ.
  - 2 points: exactly one of these is wrong, such as the opposite vector, the rotation in place of its inverse, or arctan(y/x).
  - 0 points: two or more are wrong, or the drone's orientation is not used.
  - [check: part2-to-the-ground] is evidence, but the code decides.

- **The path, the distance, the orientation and the local angles are plotted, with labeled axes** (part (2), +2 points)

  Judge [student file: flight], and not what the code should draw. Compare it with [document: ref-flight].
  - 2 points: all four are there, with units and names, and look like the reference.
  - 1 point: one is missing or wrong, or labels are missing.
  - 0 points: two or more are missing or wrong, or the file is missing.
  - Not judged: colors, a 3D path in place of one from above, yaw or φ shown with a jump of 360 degrees, or the angle from straight down in place of θ.
  - This comes before the points above: angles that the code computes wrong lose their points there. Take nothing off here if the plot shows what that code computes.

- **The README gives the closest point and the largest angle, and the drone's pitch and roll at that time** (part (2), +3 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: the smallest distance and its time.
  - 1 point: the largest angle and its time.
  - 1 point: the pitch and the roll at that time, about 27 degrees with the nose down, and 0. Either sign of the pitch is right if it says that the nose is down, or if the sign is that of SciPy and Sionna, which is positive.
  - Numbers that follow from a mistake in the code already lost points there, and count as given here. Judge the pitch and roll at the student's own time.

- **The Sionna simulation has the right frequency, positions, orientations and polarizations** (part (3), +4 points)

  Judge [student file: code].
  - 4 points: the frequency is 28 GHz; the position and the full orientation of the drone (yaw, pitch and roll, in radians) are set at each time; the ground antenna is tr38901 with a pitch of −90 degrees; V and H are both simulated; and the net loss comes from the received power.
  - 2 points: exactly one of these is wrong or missing.
  - 0 points: two or more are wrong or missing, or the loss with real antennas is not from Sionna.
  - Also right: look_at toward a point above the ground station, two simulations in place of a VH array, the drone as the receiver, and the Friis formula for loss_iso.
  - [check: part3-friis], [check: part3-points-up], [check: part3-v-and-h] and [check: part3-sionna-and-gains] are evidence, but the code decides.

- **The plots show the net loss for isotropic, V and H with the limit, and the gains and polarization loss below** (part (3), +2 points)

  Judge [student file: link-up], and not what the code should draw. Compare it with [document: ref-up].
  - 2 points: both plots are there with units and names, and all curves look like the reference.
  - 1 point: one curve is missing or wrong, or the limit or some labels are missing.
  - 0 points: more is missing or wrong, V and H are the same curve, or the file is missing.
  - Not judged: colors, which way the loss axis goes, and the polarization loss as a positive or a negative number.
  - This comes before the points above: a loss or a gain that the code computes wrong loses its points there. Take nothing off here if the plot shows what that code computes. But V and H as the same curve earns 0 points here, whatever the reason.

- **The README has the table: largest net loss, its time, and the percent of the time above the limit** (part (3), +2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 2 points: all three numbers for isotropic, V and H, and they agree with [student file: link-up].
  - 1 point: one row or one column is missing, or does not agree with the plot.
  - 0 points: more is missing, or there is no table or list.
  - If the plot is wrong or is another plot, it lost its points there. Then compare the numbers with what the code computes, and take nothing off here for the plot.

- **The README breaks down the worst time into its four numbers, names the antenna that costs the most, and says when real antennas help** (part (3), +2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: the isotropic loss, both gains and the polarization loss at the worst time for V, and the antenna that costs the most by those numbers.
  - 1 point: it says that real antennas are better than isotropic ones when the drone is high in the sky, near the station, and worse when it is far away and low.
  - Naming only the distance as the cause earns nothing: the isotropic curve has the same distance.

- **At each time, the ground antenna points at the drone, in Sionna and in the gains** (part (4), +3 points)

  Judge [student file: code].
  - 3 points: the orientation is found again at each time from the drone's position, by look_at or by angles with the right signs, and the same orientation is used in Sionna and for gain_track.
  - 2 points: it is right in Sionna, but gain_track is missing or uses another orientation.
  - 1 point: it points toward the drone with one mistake, such as the sign of the pitch.
  - 0 points: the orientation does not change along the flight.
  - Also right: a constant gain_track equal to the antenna's peak gain, with the reason in a comment or in the README.
  - [check: part4-on-target], [check: part4-v-and-h] and [check: part4-sionna-and-gains] are evidence, but the code decides.
  - A mistake that is the same as in part 3 lost its points there, and not here again.

- **The plots show the net loss for isotropic, V and H with the limit, and a constant ground gain below** (part (4), +2 points)

  Judge [student file: link-track], and not what the code should draw. Compare it with [document: ref-track].
  - 2 points: both plots are there with units and names, all curves look like the reference, and the gain of the ground antenna is constant.
  - 1 point: one curve is missing or wrong, or the limit or some labels are missing.
  - 0 points: more is missing or wrong, it is the plot of part 3, or the file is missing.
  - Not judged: colors, which way the loss axis goes, and the polarization loss as a positive or a negative number.
  - This comes before the points above: a loss or a gain that the code computes wrong loses its points there. Take nothing off here if the plot shows what that code computes. But V and H as the same curve, or the plot of part 3, earns 0 points here, whatever the reason.

- **The README compares the two ground antennas: largest net loss, its time, and time above the limit, in V and H** (part (4), +1 point)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: all numbers are there, and those for tracking agree with [student file: link-track], with at most one that does not.
  - 0 points: a number is missing, or two or more do not agree.
  - If the plot is wrong or is another plot, it lost its points there. Then compare the numbers with what the code computes, and take nothing off here for the plot.

- **The README breaks down the worst times: the drone's antenna for V, while it brakes, and polarization for H** (part (4), +2 points)

  Judge [student file: readme]. The numbers are in [document: ref-results].
  - 1 point: for V, it gives the four numbers, and says that the drone's antenna costs the most, and that the drone is braking.
  - 1 point: for H, it gives the four numbers, and says that polarization costs the most.

- **The README recommends one change, and uses the student's numbers to say how much it helps** (part (4), +2 points)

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
