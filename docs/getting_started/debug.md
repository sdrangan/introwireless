---
title: Run and Debug a Lab
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 5
---

# Run and Debug a Lab

A lab is a list of small steps. You write a piece of code, run its step, look at what it made, and run its check. This page
explains the steps, and how to stop in your code and look at your variables in VS Code. It is the same for every lab
with a `lab_build.py`, on Windows, Mac and Linux.

## The steps

You write your code in the lab's files, such as `antenna.py`. The file `lab_build.py` calls it, one step at a time, and
you don't change that file. To see the steps, run this in the lab's folder:

```bash
python lab_build.py --list
```

Lab 1 starts like this:

```
  YOU   write_read          Complete the TODO in read(), in antenna.py: the angle theta
  runs  read                Read the antenna's fields and their angles
  runs  read_check          Look at the angles, and at the directions of the fields
```

| Kind of step | Example | What it does |
|---|---|---|
| `YOU` | `write_read` | Nothing runs. It tells you what to write |
| `runs`, your code | `read` | Calls your function, and keeps the variables that it sets |
| `runs`, a check | `read_check` | Compares your numbers with what they should be. Its name ends in `_check` |
| `paid` | `grade_part1` | Has a part graded with your API key. It never runs by itself, only if you ask for it with `--grade` |

## What to run

For each piece that you write:

1. **Run its step.** `--through` runs the lab from the start up to that step, so the earlier pieces run too.

   ```bash
   python lab_build.py --through read
   ```

2. **Look at a few values.** Before you look, say what you expect. Print them, or [stop in your code](#stop-and-look-at-your-variables).
3. **Run its check.** `Next`, at the end of the output, names it.

   ```bash
   python lab_build.py --through read_check
   ```

4. **Fix what it says,** and run the check again. When it passes, go on to the next piece.

Some pieces have no check, such as a plot. Compare those with the picture on the lab's page.

{: .important }
> **`[ran]` says that your code ran, and not that it is right.** A wrong sign or a wrong unit runs without an error. Only a check
> prints `[ok]`.

## What the output says

| Mark | On a step | On a check |
|---|---|---|
| `[ran]` | Your code ran. Nothing has checked the result yet | |
| `[ok]` | | This result looks right |
| `[TODO]` | You have not written this piece yet | |
| `[FIX]` | Your code stopped with an error. It names the line | This result is wrong. It says what you have, and what to look at |
| `[wait]` | It needs something from an earlier step. Fix that one first | The same |

If there is more than one, start with the first. The later ones often follow from it.

The checks are free, and you can run them as often as you like. They are a first look, and not your grade: the grader also reads
your code, your plots and your README.

## Debug in VS Code: before the first time

1. In VS Code, open the folder of your work repo, `introwireless-work`, and not `wireless` or the lab's folder.
2. If VS Code offers to install the recommended extensions, say yes. They are Microsoft's **Python** and **Python Debugger**.
3. See that your work repo has a folder `.vscode` with the file `launch.json`. If not,
   [add it](#if-something-goes-wrong).

F5 uses the class's Python by itself, if it is in `wireless/.venv` as in the [set-up](./repo.md#set-up-your-computer).

## Run up to a step

1. **Open one of the lab's files,** such as `antenna.py` of Lab 1. F5 runs the `lab_build.py` that is in the same folder.
2. **Press F5.** The first time, choose **Lab: run up to a step**, if VS Code asks. To choose it yourself, use the menu at the top of
   the **Run and Debug** view.
3. **Type the name of the step,** such as `read`, and press Enter. `python lab_build.py --list` shows the names.

The output is in the terminal. The run button at the top right of a file is different: it runs only that file, which for a lab does nothing
that you can see.

This never has your work graded, so it is free.

## Stop, and look at your variables

1. **Click to the left of a line number** in your function. A red dot appears: a *breakpoint*. Choose a line *after* the one that
   you want to look at. In Lab 1's `read()`, the last line, `return`, is there for this.
2. **Press F5,** and type the step.
3. **The program stops before it runs that line.** The line is highlighted.
   * The **Variables** view shows the variables of your function. Open `self` for those that start with `self.`
   * The **Debug Console** takes any Python: `self.phi.shape`, or `self.theta[0], self.theta[-1]`
4. **Step Over (F10)** runs one line, and **Continue (F5)** runs to the next breakpoint, or to the end.

If the line that you want to look at is the last one of a function, add a line with `return` below it, and put the breakpoint there. After the
last line, the debugger leaves the function, and its variables are gone from view.

Without a debugger, a `print` in your function does the same job:

```python
print(self.phi.shape, self.phi[0], self.phi[-1])
```

## Then run the check

Press F5 again, and type the check's name, such as `read_check`. It is the step that compares your numbers with
what they should be.

* **A failed check does not stop the debugger,** since your code had no error. It prints `[FIX]`, and what to look at. Set a breakpoint in
  your function to see where the value goes wrong.
* **An error does stop it,** at the line in your code. A piece that you have not written yet stops it too, with
  `NotImplementedError`.

## Choose the class's Python

F5 finds `wireless/.venv` by itself. The rest of VS Code, such as its terminal and the run button, uses the Python that you choose:

1. Open the Command Palette, with Ctrl+Shift+P, or Cmd+Shift+P on a Mac.
2. Type **Python: Select Interpreter**, and press Enter.
3. Choose the one in `wireless/.venv`. If it is not in the list, because it is outside of the open folder, choose **Enter interpreter path**, and
   then **Find**. Select this file in your `wireless` folder:
   * On Windows, `.venv\Scripts\python.exe`
   * On Mac or Linux, `.venv/bin/python`

**If your packages are somewhere else,** such as in a conda environment, select that one here. Then delete the lines that start with
`"windows"`, `"osx"` and `"linux"` in `.vscode/launch.json`, and F5 uses the one that you selected.

## If something goes wrong

| What you see | What to do |
|---|---|
| There is no `.vscode/launch.json` | Your work repo is older than this file. Download [launch.json](https://raw.githubusercontent.com/sdrangan/introwireless-work-template/main/.vscode/launch.json), and save it in a folder `.vscode` at the top of your work repo. Or ask your agent to do it |
| `Variable ${fileDirname} can not be resolved`, or `lab_build.py` is not found | Open one of the lab's own files, such as `antenna.py`, click in it, and press F5 again |
| `No module named 'llmgrader_lab'`, or `'sionna'` | This is another Python. [Choose the class's Python](#choose-the-classs-python) |
| The Python in `.venv` is not found | Do the [set-up](./repo.md#set-up-your-computer), with `.venv` in `wireless`. If your packages are somewhere else, see [above](#choose-the-classs-python) |
| A step that is not a check prints `[ok]`, or `Next` skips the check | Your tool is older than 0.11.1. With the class's environment active, run `pip install --upgrade llmgrader-lab` |
| `invalid choice` | The step's name is not right. The message lists the names |
| It does not stop at the red dot | That line did not run. See that the step you typed is the one that calls your function, and that no earlier step failed |
