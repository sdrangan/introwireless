---
title: Set-Up
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 1
---

# Set-Up

There is nothing to download or install. For now the course is slides, questions and demos, and all
of them run in a browser.

| To use | You need |
|---|---|
| Slides | A browser |
| Questions | A browser, and an [API key](#api-key-for-the-questions) to have your answers graded |
| Demos | A Google account, for Google Colab. You do not need a GPU. |
| Submitting assignments | [Gradescope](#gradescope-nyu-students), for NYU students only |

## API key for the questions

An AI model from OpenAI or Anthropic grades your answers, and you need a key from one of them. The
[LLM Grader student guide](https://sdrangan.github.io/llmgrader/docs/student/) shows
[how to get a key](https://sdrangan.github.io/llmgrader/docs/student/openai.html). You pay the company
for what you use, and the cost is typically low.

## Gradescope (NYU students)

If you are taking the class at NYU, you also need access to the course on
[Gradescope](https://www.gradescope.com/), to submit assignments.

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
