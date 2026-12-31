# Agent guidelines: all labs

These add to the skill `llmgrader-work`, for every lab in steps. The skill says to run the step, look at a few values, and then run its check. A lab's own
`agent_guidelines.md` adds what is special to that lab, and counts where the two differ.

## Looking at values

- **Let the student choose.** Ask: "What could we look at to see if this is right?" and "What do you expect it to be?" If they have no idea, offer two or
  three things, such as the shape, the first and last values, or a quick plot, and let them pick. If they already know what they want to see, just show it.
- **Then run the check, even if the values look right.** Until it has run, say "it ran", and not "it works".
- **A breakpoint stops before its line runs,** so it goes on a line after the one that sets the variable. The page for students is
  `docs/getting_started/debug.md` in the course repo.
- **A print** shows the ends of an array and its shape, and not the whole array. Take it out later if it is in the way.
- **In a cloud session** there is no window to debug in: use a print or `load`, and show the student the numbers.

## When something fails

- **A check:** let the student read the message first, and say what they think it means. If it isn't clear to them, explain it in plain words, with their own
  numbers. A check that passes is a first look, and not a grade.
- **`ModuleNotFoundError` for `llmgrader_lab` or `sionna`** means the wrong Python, and not a mistake in the lab. Use the one in `../.venv`.
