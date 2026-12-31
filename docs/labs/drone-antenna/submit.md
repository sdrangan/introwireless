---
title: Check and Submit
parent: "Lab 1: A Drone Antenna"
grand_parent: Labs
nav_order: 3
---

# Check and Submit

You submit your lab's folder once, and the portal grades all four parts. There are two ways:

* **From the terminal.** One command sends your files, and shows the feedback.
* **On the portal's page.** Give a link to GitHub, or choose the folder or a zip file.

The grader and the cost are the same. Use one way for the whole lab, because the two do not share their grades.

Either way, we recommend that you keep your work on GitHub, in a private repository.

Run the commands on this page from the top of `introwireless-work`, with your
[virtual environment](../../getting_started/setup.md#your-computer) active.

## 1. Check your code

```bash
llmgrader_work check labs/drone-antenna
```

This is free. It runs all of the steps, and marks each check `[ok]` or `[FIX]`. A failed check takes no points by itself, and
passing every check is not a full score. The grader also reads your code, your plots and your README.

So look at these yourself:

* Open the four plots. Each axis has a label, and each curve has a name.
* `README.md` has a section for each part, with the numbers and tables that the part asks for.
* `RUBRIC.md` has the points for each part. After you are graded, the feedback shows what you earned and what is missing.

## 2. Keep the run

```bash
llmgrader_work copy_results labs/drone-antenna
```

This copies your plots and the results of the checks from `results/` to `results_final/`, which is graded. Your folder
should then have:

```
labs/drone-antenna/
├── README.md
├── antenna.py
├── flightpath.py
├── link.py
├── tracking.py
└── results_final/
    ├── patterns.png
    ├── flight.png
    ├── link_up.png
    ├── link_track.png
    └── drone-antenna.json    # the results of the checks
```

The other files that you started with can stay there.

Then see if everything is ready. This is free too:

```bash
llmgrader_work grade labs/drone-antenna --dry-run
```

## 3. Push it to GitHub

```bash
git add labs/drone-antenna
git commit -m "Drone antenna lab"
git push
```

This is your backup, since the portal does not keep the files that you send. If you will paste a link into the portal,
it is also what gets graded. The commands on this page do not check that you pushed, so look at the folder on GitHub.

If you do not use Git, skip this step.

## 4. Have it graded

You need an [API key](../../getting_started/setup.md#api-key-for-the-questions), as for the other questions.

### From the terminal

[Save your key](../../getting_started/setup.md#use-your-key-in-the-terminal) once. Then:

```bash
llmgrader_work grade labs/drone-antenna
```

It asks you first, because each grade is paid with your key. The files come from the folder on your computer, so you
need no link and no token. The feedback is printed, and is also in `grades/feedback.html`.

The next grade replaces this one. To keep it as the one that counts:

```bash
llmgrader_work copy_grades labs/drone-antenna
```

This is free, and copies it to `grades_final/`. Push that folder too, if your repository is private.

### On the portal's page

1. Open the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless).
2. Select **File → Switch View → Grade**.
3. In the **Unit** menu, choose **Lab 1: A Drone Antenna**. In the **Question** menu, choose **Drone antenna**.
4. Leave **Part** at **All**.
5. Next to **Submit from**, choose how you submit:
   * **Private GitHub:** for a private repository, such as your `introwireless-work`. The first time, [make a token on
     GitHub, and save it in the portal](https://sdrangan.github.io/llmgrader/docs/student/private.html). Then open your
     lab's folder on GitHub, and paste its address into the answer box. It looks like
     `https://github.com/<your-username>/introwireless-work/tree/main/labs/drone-antenna`.
   * **GitHub link:** for a public repository. Paste the address of the folder in the same way.
   * **Folder:** choose `labs/drone-antenna` in your `introwireless-work`. The page lists the files that it will send,
     and sends no others.
   * **Zip file:** choose a zip of that folder.
6. Press **Grade**. If a file is missing, the portal says which one before it grades. Choose **Cancel**, fix it, and
   try again.

{: .warning }
> A key or a token is like a password. Never put one in a file of your repository, and never give it to an AI assistant.

### Improve your score

Read the feedback. It gives the points for each part, and says what is missing. Change your work, repeat steps 1 to 3,
and have it graded again. If you gave a link, it stays the same, because the portal reads your latest push. If you chose
a folder or a zip on the page, choose it again.

**To get feedback on one part before you finish the others,** add `--part 1` to `check` and to `grade`. On the page,
choose its number in the **Part** menu. Only that part's files are needed. Have **all** of the parts graded together
at the end, for the grade that you submit.

## 5. Submit on Gradescope (NYU students)

A grade is not a submission. The due date is on Gradescope.

1. **Get the zip file,** in the same way that you had the lab graded:
   * **From the terminal:** run `llmgrader_work submit labs/drone-antenna`. It uses the grades in
     `grades_final/`, shows your score, and writes `grades_final/submission.zip` in the lab's folder. It does not send it to Gradescope.
   * **On the portal's page:** select **File → Switch View → Dashboard**, check your points for the lab, and press
     **Download Submission**.
2. **Upload that file** to the lab's assignment on [Gradescope](https://www.gradescope.com/).

Gradescope does not grade the lab again. It reads the score from the file.

## Ask your AI agent

`start` also adds a skill for AI agents, such as Claude Code, GitHub Copilot and Codex, to your repository. Open yours in `introwireless-work`,
and say, for example:

* *I am stuck on Part 2. How do I start?*
* *Grade this and give me the feedback.*

Each time you ask for a grade, you pay for one.

## If something goes wrong

| What you see | What to do |
|---|---|
| `llmgrader_work` is not found | Activate your [virtual environment](../../getting_started/setup.md#your-computer). If it is active, run `pip install --upgrade llmgrader-lab` |
| `llmgrader_lab` is not found | That is the old name. Use `llmgrader_work` |
| `has no responses.xml` | Run `git pull` in `introwireless`. Then, in `introwireless-work`, run `llmgrader_work start ../introwireless/labs/drone-antenna` again. It keeps your work |
| `with no key of yours` | [Save your key](../../getting_started/setup.md#use-your-key-in-the-terminal) |
| `copy_grades` or `set_key` is an `invalid choice` | Run `pip install --upgrade llmgrader-lab` |
| `No module named 'llmgrader_lab.steps'` | Your tool is older than 0.10. Run `pip install --upgrade llmgrader-lab` |
| A step says `[wait]` | It uses something from an earlier step. Fix the step that it names first |
| `it did not make patterns.png`, or another plot | Your method has to return its figure. End it with `return fig` |
| `changed since the last run`, or `out of date` | Repeat steps 1 to 3 of this page |
| `is private, or does not exist` | On GitHub, open the repository's **Settings**, and see if it is private. If so, choose **Private GitHub**, or send the folder |

[Answering in Your Own Editor](https://sdrangan.github.io/llmgrader/docs/student/local.html#if-something-goes-wrong)
and [Doing a Lab](https://sdrangan.github.io/llmgrader/docs/student/lab.html#if-something-goes-wrong) list more.
