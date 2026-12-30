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
| Labs and projects | [Your own GitHub repository](./repo.md) and [your computer](#your-computer) |
| Submitting assignments | [Gradescope](#gradescope-nyu-students), for NYU students only |

## API key for the questions

An AI model from OpenAI or Anthropic grades your answers, and you need a key from one of them. The
[LLM Grader student guide](https://sdrangan.github.io/llmgrader/docs/student/) shows
[how to get a key](https://sdrangan.github.io/llmgrader/docs/student/openai.html). You pay the company
for what you use, and the cost is typically low.

### Use your key in the terminal

On the portal's page, you save your key in the browser. To have
[your answers](./questions.md#in-your-repository-by-hand) or [a lab](../labs/drone-antenna/submit.md#from-the-terminal)
graded from the terminal, save the key once on your computer. After you
[install the packages](#your-computer), run:

```bash
llmgrader_work set_key
```

Paste the key, and press Enter. It stays hidden while you do. It is saved in your home folder, outside your repositories, and is there the next time.

Never put a key in a file of your repository, or in a chat with an AI assistant. If you work with
[Claude Code](./questions.md#in-your-repository-with-an-agent), ask it to run `set_key`: a window opens for you to paste the key.

If you already set `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`, that works too. A saved key comes first.

## Gradescope (NYU students)

If you are taking the class at NYU, you also need access to the course on
[Gradescope](https://www.gradescope.com/). [Submitting on Gradescope](./gradescope.md) shows how to submit.

## GitHub

You do the labs and projects in a private GitHub repository of your own.
[Your Repository](./repo.md) shows how to create it, and where each lab goes. Do that first, so that you
have the two repositories side by side in a folder named `wireless`.

## Your computer

You need [Git](https://git-scm.com/) and Python 3.10 or later. You do not need a GPU. The steps use a
terminal: PowerShell on Windows, or Terminal on a Mac.

1. **Clone the class's repository and your own** into a folder named `wireless`. See
   [Your Repository](./repo.md#clone-both-repositories). Then stay in that folder.

2. **Create a virtual environment** next to the two repositories. It keeps the packages for this class apart from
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
├── .venv/                 # the packages
├── introwireless/         # the class: read it, and do not edit it
└── introwireless-work/    # your work
```

**To run a demo,** start Jupyter with `jupyter lab`, and open a notebook in `introwireless/demos`.

**To get new material,** run `git pull` in `introwireless`. That is why you work in your own repository:
your changes and ours never collide.

**To start a lab,** see [Your Repository](./repo.md#start-a-lab).
