---
title: Your Repository
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 2
---

# Your Repository

You do the questions, labs and projects in a GitHub repository of your own. It sits next to the class's repository on your
computer:

| Repository | What it is | You |
|---|---|---|
| `introwireless` | The class: slides, demos, and the starting files of each lab | Read it, and do not edit it |
| `introwireless-work` | Your answers, labs and projects | Write in it, and push it to GitHub |

To submit a lab, you send its folder from your computer, or give the grader a link to it on GitHub.

## Create your repository on GitHub

1. **Create an account** at [github.com](https://github.com/), if you do not have one.

2. **Copy the class's template.** Open
   [introwireless-work-template](https://github.com/sdrangan/introwireless-work-template), and select
   **Use this template → Create a new repository**. Then:
   * Name it `introwireless-work`. Another name works too, but these pages use this one.
   * Choose **Private**, since your answers and grades will be in it.

The template has a few files that tell an AI agent, such as Claude Code, GitHub Copilot or Codex, about this class. You can use it with any editor.

{: .warning }
> **Do not fork the template.** A fork of a public repository cannot be private, and your classmates could read your answers there.

{: .note }
> Never put an API key or a password in a repository, not even in a private one. Deleting the file later does not remove it from
> the history.

**If you already have an `introwireless-work`,** you can keep it. Make it private in its **Settings** on GitHub.

**If you give the portal a link to a lab** in your private repository, you
[make a token once](https://sdrangan.github.io/llmgrader/docs/student/private.html), so that it can read the repository. From the
terminal you need no token.

**For a project that is graded from its link,** the repository has to be public. Make a public repository just for the project.

## Set up your computer

You do this once. You need [Git, Python and VS Code](./setup.md#your-computer) first. At the end, you have one folder for
the class, with three things side by side:

```
wireless/
├── .venv/                 # the Python packages
├── introwireless/         # the class: read it, and do not edit it
└── introwireless-work/    # your work
```

An agent can do most of it. In the cloud, at [claude.ai/code](https://claude.ai/code), you can skip this part.

### With an agent

1. **Clone your own repository** into a new folder for the class. In a terminal (PowerShell on Windows, or Terminal on a Mac):

   ```bash
   mkdir wireless
   cd wireless
   git clone https://github.com/<your-username>/introwireless-work.git
   ```

2. **Open the folder `introwireless-work` in VS Code,** and not `wireless`. That is where your agent finds its instructions.

3. **Ask your agent:**

   > Set up my computer for this class: get the class's repository, make the Python environment, and install the packages.
   > Then test that Sionna works.

   It asks before it installs anything. The class's repository and `.venv` go in `wireless`, outside of the open folder, so
   some agents ask for permission to work there. Say yes.

4. **[Save your API key](#save-your-api-key).**

### By hand

In a terminal (PowerShell on Windows, or Terminal on a Mac):

1. **Clone both repositories** into a new folder for the class:

   ```bash
   mkdir wireless
   cd wireless
   git clone https://github.com/sdrangan/introwireless.git
   git clone https://github.com/<your-username>/introwireless-work.git
   ```

   Stay in `wireless` for the next steps.

2. **Create a virtual environment.** It keeps the packages for this class apart from everything else.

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

### Save your API key

You need your [API key](./setup.md#api-key-for-the-questions) on your computer to have your work graded from there. You save
it once.

* **With an agent,** ask it to *save my API key*. It runs `llmgrader_work set_key`, and a window opens for you to paste the key.
  The agent does not see it. Never paste the key into the chat.
* **By hand,** run this with your environment active, paste the key, and press Enter. It stays hidden while you do:

  ```bash
  llmgrader_work set_key
  ```

The key is saved in your home folder, outside your repositories. If you already set `OPENAI_API_KEY` or
`ANTHROPIC_API_KEY`, that works too. A saved key comes first.

### Use it

* **In VS Code,** choose the environment once with **Python: Select Interpreter**, in the Command Palette. It is the one in
  `wireless/.venv`.
* **To run a demo,** start Jupyter with `jupyter lab`, and open a notebook in `introwireless/demos`.
* **To get new material,** run `git pull` in `introwireless`. That is why you work in your own repository:
  your changes and ours never collide.

## Where the labs and projects go

Each lab has a folder in `labs/`, with the same name in both repositories. A project can have a folder in
`projects/`, or a repository of its own.

```
wireless/
├── .venv/                    # the packages, from the set-up
├── introwireless/            # the class
│   └── labs/
│       └── drone-antenna/    # the starting files of Lab 1
└── introwireless-work/       # yours
    ├── units/
    │   └── free-space/problems/   # your answers for Unit 1
    ├── labs/
    │   └── drone-antenna/    # your Lab 1
    └── projects/
        └── my-project/       # a project
```

You do not make the lab folders yourself. For each lab, `llmgrader_work start` makes the folder in your repository
and copies the starting files into it.

## Start a lab

With an agent, say *Start lab 1*. By hand:

1. **Get the newest class material:**

   ```bash
   cd introwireless
   git pull
   ```

2. **Go to the top of your own repository:**

   ```bash
   cd ../introwireless-work
   ```

3. **Copy the starting files.** For Lab 1:

   ```bash
   llmgrader_work start ../introwireless/labs/drone-antenna
   ```

   The files are now in `introwireless-work/labs/drone-antenna`. Run the `llmgrader_work` commands from the top of
   your repository, with your [virtual environment](#by-hand) active. Run `python lab_build.py` in the
   lab's folder.

If we update a lab, run the same steps again. They never overwrite your work.

Then follow the lab's page, such as [Lab 1](../labs/drone-antenna/). Its last page explains
[how to submit](../labs/drone-antenna/submit.md).
