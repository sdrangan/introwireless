---
title: Set-Up
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 1
---

# Set-Up

You can start with a browser. The labs also need Python and Git on your computer, so set those up
before the first lab.

| To use | You need |
|---|---|
| Slides | A browser |
| Questions | A browser, and an [API key](#api-key-for-the-questions) to have your answers graded |
| Demos | A Google account, for Google Colab, or [your computer](#your-computer) |
| Labs and projects | [A GitHub repository](#github) and [your computer](#your-computer) |
| Submitting assignments | [Gradescope](#gradescope-nyu-students), for NYU students only |

## API key for the questions

An AI model from OpenAI or Anthropic grades your answers, and you need a key from one of them. The
[LLM Grader student guide](https://sdrangan.github.io/llmgrader/docs/student/) shows
[how to get a key](https://sdrangan.github.io/llmgrader/docs/student/openai.html). You pay the company
for what you use, and the cost is typically low.

## Gradescope (NYU students)

If you are taking the class at NYU, you also need access to the course on
[Gradescope](https://www.gradescope.com/), to submit assignments.

## GitHub

You do the labs and projects in a repository of your own on GitHub. To submit a lab, you give the
grader a link to its folder.

1. **Create an account** at [github.com](https://github.com/), if you do not have one.

2. **Create a repository** for your work. Select **+ → New repository**, and then:
   * Give it any name, such as `wireless-work`.
   * Make it **Public**. The grader cannot read a private repository.
   * Turn on **Add README**.
   * Under **Add .gitignore**, choose **Python**.

3. **Give each lab or project its own folder**, such as `labs/drone-antenna`. You can keep them all in one
   repository, or use a separate repository for each. Either is fine.

{: .note }
> Anyone can read a public repository. Never put an API key, a password or personal information in it.
> Deleting the file later does not remove it from the history.

## Your computer

You need [Git](https://git-scm.com/) and Python 3.10 or later. You do not need a GPU. The steps use a
terminal: PowerShell on Windows, or Terminal on a Mac.

1. **Make a folder for the class,** and clone two repositories into it: the class's, and your own.

   ```bash
   mkdir wireless
   cd wireless
   git clone https://github.com/sdrangan/introwireless.git
   git clone https://github.com/<your-username>/wireless-work.git
   ```

2. **Create a virtual environment** next to them. It keeps the packages for this class apart from
   everything else.

   ```bash
   python -m venv .venv
   ```

   On some Macs and Linux computers, the command is `python3`.

3. **Activate it.** Do this again each time you open a new terminal.

   On Mac or Linux:

   ```bash
   source .venv/bin/activate
   ```

   On Windows, in PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   If Windows says that running scripts is disabled, run
   `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, and try again.

4. **Install the packages:**

   ```bash
   pip install -r introwireless/requirements.txt
   ```

5. **Test it:**

   ```bash
   python -c "import sionna.rt; print('Ready')"
   ```

   Without an NVIDIA GPU, Sionna RT also needs the LLVM library. If you see a message about LLVM, follow
   the [Dr.Jit instructions](https://drjit.readthedocs.io/en/latest/what.html#backends).

You should now have:

```
wireless/
├── .venv/            # the packages
├── introwireless/    # the class: read it, and do not edit it
└── wireless-work/    # your work
```

**To run a demo,** start Jupyter with `jupyter lab`, and open a notebook in `introwireless/demos`.

**To get new material,** run `git pull` in `introwireless`. That is why you work in your own repository:
your changes and ours never collide.

## Doing a lab

The example is [Lab 1](../labs/drone-antenna/). The other labs work the same way.

1. **Copy the starting files** into your repository:

   ```bash
   cd wireless-work
   llmgrader_lab start ../introwireless/labs/drone-antenna
   ```

2. **Do the lab** in `labs/drone-antenna`, one part at a time. The
   [lab's page](../labs/drone-antenna/) shows what your plots should look like.

3. **Check it** as often as you like. This runs your code, and says what to fix:

   ```bash
   llmgrader_lab check labs/drone-antenna --part 1
   ```

4. **Keep a run, and push it.** The first command copies your results to `results_final`, which is what you
   submit. The grader sees only what is on GitHub.

   ```bash
   llmgrader_lab copy_results labs/drone-antenna --part 1
   git add labs/drone-antenna
   git commit -m "Antenna pattern"
   git push
   llmgrader_lab check labs/drone-antenna --part 1 --submit
   ```

   The first time, Git asks you to sign in to GitHub. The last command looks for missing files and work that
   is not pushed. When all is well, it prints a link.

5. **Get feedback from your own AI,** if you like. The rubric is in the lab's folder. Its score is only an
   estimate.

6. **Paste the link** into the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless).
