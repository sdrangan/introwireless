---
title: Getting Started
parent: Introduction to Wireless
nav_order: 1
---

# Getting Started

There is nothing to download or install. For now the course is slides, questions and demos, and all
of them run in a browser.

| To use | You need |
|---|---|
| [Slides](#slides) | A browser |
| [Questions](#questions) | A browser, and an API key to have your answers graded |
| [Demos](#demos) | A Google account, for Google Colab |
| [Submitting assignments](#submitting-assignments-nyu-students) | Gradescope, for NYU students only |

## Slides

Open them from the page of each [unit](../units/).

## Questions

The questions are on the
[LLM Grader portal](https://llmgrader-e6o7.onrender.com/c/introwireless). You write an answer, and an AI
model grades it and gives you feedback.

The [LLM Grader student guide](https://sdrangan.github.io/llmgrader/docs/student/) shows how to use the
portal, and how to get the OpenAI or Claude API key that it needs for grading.

## Demos

Each [demo](../demos/) is a Python notebook. On its page, select **Open in Google Colab**, then run the
cells in order. You do not need a GPU.

## Submitting assignments (NYU students)

If you are taking the class at NYU, you also need access to the course on
[Gradescope](https://www.gradescope.com/). You download your graded answers from the portal and upload
them there. See
[how to submit](https://sdrangan.github.io/llmgrader/docs/student/dashboard.html).

## Running the demos on your computer

This is optional. You need [Git](https://git-scm.com/) and Python 3.10 or later.

1. Clone the repository:

   ```bash
   git clone https://github.com/sdrangan/introwireless.git
   cd introwireless
   ```

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On some Macs and Linux computers, the command is `python3`.

3. Activate it. Do this again each time you open a new terminal.

   On Mac or Linux:

   ```bash
   source .venv/bin/activate
   ```

   On Windows, in PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Start Jupyter, and open a notebook in the `demos` folder:

   ```bash
   jupyter lab
   ```

Without an NVIDIA GPU, Sionna RT also needs the LLVM library. If the import fails with a message about
LLVM, follow the [Dr.Jit instructions](https://drjit.readthedocs.io/en/latest/what.html#backends), or use
Colab.

## Labs

*Planned.* Instructions for the [labs](../labs/) will be added here.
