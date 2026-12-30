# Lab 1: A Drone Antenna

> This file says what to submit, and the points of each part. Your own AI assistant can
> use it to help you. The instructor shows the rubric only with a grade.

## How to do this lab, and submit it

1. In your work repo, beside your copy of the course repo, `llmgrader_work start ../introwireless/labs/drone-antenna` copies this folder into yours. Copying it by hand is fine too.
2. Do the work there. These files must be at these paths, capitals included:
   - `README.md` (`readme`): The numbers, tables and explanations that each part asks for
   - `antenna.py` (`antenna-code`): The class Antenna (parts 1, 3, 4)
   - `flightpath.py` (`path-code`): The class FlightPath, and the function local_angles (parts 2, 3, 4)
   - `link.py` (`link-code`): The class LinkUp, and the functions net_loss and show_link (parts 3, 4)
   - `tracking.py` (`track-code`): The class LinkTrack (part 4)
   - `results_final/patterns.png` (`patterns`): Directivity in V and in H (part 1)
   - `results_final/flight.png` (`flight`): The path, the distance, the orientation, and the angles (part 2)
   - `results_final/link_up.png` (`link-up`): Net loss against time, and what changes it (part 3)
   - `results_final/link_track.png` (`link-track`): Net loss against time, and what changes it (part 4)
3. In the lab's folder, `python lab_build.py` runs the lab in steps, and says how each one went. Add `--list` to see the steps, or `--through STEP` to stop after one.
4. Your code writes its files to `results/`. `llmgrader_work check labs/drone-antenna` runs the lab's checks on your code, and says what to fix.
5. `llmgrader_work copy_results labs/drone-antenna` copies that run to `results_final/`, which is graded. Do it again after any change to your code.
6. `llmgrader_work grade labs/drone-antenna` has the portal grade it, and shows the feedback. It uses your own API key, and asks before it does.
7. `llmgrader_work copy_grades labs/drone-antenna` keeps that grade as the one that counts. The next grade does not replace it.
8. `llmgrader_work submit labs/drone-antenna` writes the zip that you upload to Gradescope.

Get the commands with `pip install "llmgrader-lab>=0.10"`. You can also ask your AI agent: "Grade this and give me the feedback."

For a private repository, the portal needs a token: see [Private Repositories](https://sdrangan.github.io/llmgrader/docs/student/private.html). Never put it in a file, or give it to an AI assistant.

**Or submit it on [the portal](https://llmgrader-e6o7.onrender.com/c/introwireless/q/drone-antenna/drone-antenna):** paste the link to the private folder on GitHub, or paste the link to the folder on GitHub, or choose this folder, or choose a zip of this folder, and press Grade. Do that again after any change.

**You can check one part at a time.** Add `--part 1` to a command. The parts are 1, 2, 3, 4. Have all of them graded together at the end.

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

These run on your computer, from `lab_build.py`. They are evidence for the grader, and give no points by themselves.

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

The instructor shows this question's rubric only with a grade.
