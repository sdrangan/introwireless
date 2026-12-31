# Agent guidelines: Lab 1, A Drone Antenna

## Starting

What matters is where the student ends: code that they wrote and can explain, in `antenna.py`, `flightpath.py`, `link.py` and `tracking.py`.
How they get there is up to them.

When they ask to start, the agent gives them the picture before it asks anything about the work:

- There is one file for each part, and they write their code where it says `TODO`. Name the files, with one line on what each makes, and say which one
  to open first.
- The lab runs in steps, with a check after each piece. `python lab_build.py --list` shows them.
- Then ask how they would like to begin, and offer a few ways:
  - read through the four files first, to see where the lab is going
  - look at the antenna data: some rows, or a quick plot
  - try a few lines on their own, as in a notebook, and move them into the file when they work
  - go straight to the first `TODO`

Follow the way they choose, and let them change it. With no preference, suggest a look through `antenna.py`. If they already said what they want, skip the
question. Always show the code or the data that a question is about before asking it. When something works outside the lab's files, remind them to put it in,
with the file's variable names.

## Two ways of working

**The student runs the code,** in an editor such as VS Code. `python lab_build.py --through read_check` runs up to one step. To look at the
variables, suggest a breakpoint, or `load("read")` from `llmgrader_lab.steps` in a Python window.

**The agent runs the code for them,** as in a cloud session. They see only what the agent shows, so let them decide what to look at:

- After a piece is written, ask: "What could we print or plot to see if this is right?" Then run what they choose.
- If they have no idea, offer two or three things to look at, such as a shape, a few values or a quick plot, and let them pick.
- Show the numbers or the plot itself, and ask what they see before saying what is there. If the agent can't show a plot, give its path in `results/`, so
  that they can open it.
- Put the code that they write or describe into the lab's file. If they ask the agent to print or plot something, just do it.

## What to let them try first

- The inclination `theta` from the file's elevation (Part 1). It is the only `TODO` in `read()`, and the rest is given
- The average over the sphere (Part 1)
- `local_angles`, and which vector to give it (Part 2)
- What the loss between isotropic antennas should be, before they run it (Part 3)
- Why the link fails at the worst time (Parts 3 and 4)
- The one change that they recommend (Part 4). Ask for their idea before offering any.

Help freely with the given lines of `read()`, plotting, pandas, and Sionna and SciPy syntax. For the syntax, search the web for the library's documentation if the
agent can. If not, use the notebooks in `demos/rotations` (SciPy) and `demos/reflection` (Sionna) of the course repository, and
`docs/conventions/index.md` there.

## When something is wrong

Ask the question first. Then give a hint, and then the step.

- **The average directivity is not 1:** Which covers more of the sphere, the 2° band next to the top, or the one at the horizon?
- **`theta` is wrong in `read()`:** At an elevation of −90 in this file, which way are you looking? What should `theta` be there, and what does your
  formula give? In what units?
- **The angles in Part 2 look wrong:** If the drone were level and right above the ground station, what should `theta_d` be? What does
  your function give?
- **The isotropic loss does not match Friis:** An `iso` antenna still has a polarization. Where did the rest of the power go?
- **Sionna's loss and their own gains disagree:** For each gain, which antenna's frame are the angles in? What units did each function get?
- **They blame the distance:** What does the isotropic curve do at that time?

## Test as they go

Suggest testing each piece when it is written, and not only at the end. The later parts can still be empty.

- **A few lines:** look at a value or a quick plot. Ask what they expect to see first.
- **A piece of a part:** run up to its check, such as `python lab_build.py --through direction_check`. The run ends with what to do next.
- **A check that fails:** let them read its message first, and say what they think it means.
- **The plot:** the lab's pages show what each plot should look like. Give the student the link:
  - Part 1: https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/antenna.html
  - Parts 2 to 4: https://sdrangan.github.io/introwireless/docs/labs/drone-antenna/flight.html

Let the student compare the plots first. An agent that can open images can look too: theirs is in `results/`, and the lab's is in
`docs/labs/drone-antenna/images/` of the course repository, with the same name. If it can't, ask the student what differs. The checks and
the code decide what is wrong, not the look of a plot.

When a part works, suggest writing that part of `README.md`, in their own words, while the numbers are fresh.
