---
title: Your Repositories
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 2
---

# Set Up Your Repositories

You work with two repositories, side by side on your computer:

| Repo | Name | What it has | Who can see it |
|---|---|---|---|
| **Course repo** | `introwireless` | Slides, demos, and the starting files of each lab. Read it, and don't change it | Everyone |
| **Work repo** | `introwireless-work` | Your answers, labs and grades. Write in it, and push it to GitHub | You choose. We recommend private |

These pages use the two names everywhere. There are two because the course repo changes during the term. You can update it at any time, and
it never collides with your work.

Later, your team makes a **project repo** for its project. You don't need it now: see [Your project repo](#your-project-repo).

## Make your work repo
{: #create-your-repository-on-github }

1. **Create an account** at [github.com](https://github.com/), if you do not have one.

2. **Copy the class's template.** Open
   [introwireless-work-template](https://github.com/sdrangan/introwireless-work-template), and select
   **Use this template → Create a new repository**. Then:
   * Name it `introwireless-work`. Another name works too, but these pages use this one.
   * Choose **Private**. We recommend it, since your answers and grades will be in it, but it is up to you.

The template has a few files that tell an AI agent, such as Claude Code, GitHub Copilot or Codex, about this class. You can use it with any editor.

{: .warning }
> **Do not fork the template.** A fork of a public repository is always public, so you could not make it private.

{: .note }
> Never put an API key or a password in a repository, not even in a private one. Deleting the file later does not remove it from
> the history.

**If you already have an `introwireless-work`,** you can keep it. To make it private or public, open its **Settings** on GitHub.

To submit a lab, you send its folder from your computer, or give the grader a link to it on GitHub. **For a link into a private work repo,** you
[make a token once](https://sdrangan.github.io/llmgrader/docs/student/private.html), so that the portal can read it. From the
terminal you need no token.

## Set up your computer

You do this once. You need [Git, Python and VS Code](./setup.md#your-computer) first. At the end, you have one folder for
the class, with three things side by side:

```
wireless/
├── .venv/                 # the Python packages
├── introwireless/         # the course repo: read it, and don't change it
└── introwireless-work/    # your work repo
```

An agent can do most of it. In the cloud, at [claude.ai/code](https://claude.ai/code), you can skip this part.

### With an agent

1. **Clone your work repo** into a new folder for the class. In a terminal (PowerShell on Windows, or Terminal on a Mac):

   ```bash
   mkdir wireless
   cd wireless
   git clone https://github.com/<your-username>/introwireless-work.git
   ```

2. **Open the folder `introwireless-work` in VS Code,** and not `wireless`. That is where your agent finds its instructions.

3. **Ask your agent:**

   > Set up my computer for this class: get the course repo, make the Python environment, and install the packages.
   > Then test that Sionna works.

   It asks before it installs anything. The course repo and `.venv` go in `wireless`, outside of the open folder, so
   some agents ask for permission to work there. Say yes.

4. **[Save your API key](#save-your-api-key).**

### By hand

In a terminal (PowerShell on Windows, or Terminal on a Mac):

1. **Clone both repos** into a new folder for the class:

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

The key is saved in your home folder, outside your repos. If you already set `OPENAI_API_KEY` or
`ANTHROPIC_API_KEY`, that works too. A saved key comes first.

### Use it

* **In VS Code,** [choose the class's Python](./debug.md#choose-the-classs-python) once. It is the one in `wireless/.venv`.
* **To run a demo,** start Jupyter with `jupyter lab`, and open a notebook in `introwireless/demos`.
* **To get new material,** run `git pull` in the course repo.

## Where your answers and labs go
{: #where-the-labs-and-projects-go }

Each unit and each lab has a folder with the same name in both repos.

```
wireless/
├── .venv/                    # the packages, from the set-up
├── introwireless/            # the course repo
│   └── labs/
│       └── drone-antenna/    # the starting files of Lab 1
└── introwireless-work/       # your work repo
    ├── units/
    │   └── free-space/problems/   # your answers for Unit 1
    └── labs/
        └── drone-antenna/    # your Lab 1
```

You do not make the lab folders yourself. For each lab, `llmgrader_work start` makes the folder in your work repo
and copies the starting files into it.

## Start a lab

With an agent, say *Start lab 1*. By hand:

1. **Update the course repo:**

   ```bash
   cd introwireless
   git pull
   ```

2. **Go to the top of your work repo:**

   ```bash
   cd ../introwireless-work
   ```

3. **Copy the starting files.** For Lab 1:

   ```bash
   llmgrader_work start ../introwireless/labs/drone-antenna
   ```

   The files are now in `introwireless-work/labs/drone-antenna`. Run the `llmgrader_work` commands from the top of
   your work repo, with your [virtual environment](#by-hand) active. Run `python lab_build.py` in the
   lab's folder.

If we update a lab, run the same steps again. They never overwrite your work.

Then follow the lab's page, such as [Lab 1](../labs/drone-antenna/). Its last page explains
[how to submit](../labs/drone-antenna/submit.md).

## Your project repo

You do the project in a team, in a repository of its own. Make it when you start the project. To work alone, ask the instructor
for permission first.

1. **One of you makes the repository** on GitHub, with **+ → New repository**. Name it after the project, such as `drone-beam-tracking`, and
   not after the class.
2. **Make it public, if you can.** Then you can show it to employers, and give a link to it in your resume. If your project uses material from
   a company, or something else that you don't want to share, make it private.
3. **Add your teammates** in **Settings → Collaborators**, so that all of you can push to it.
4. **Each of you clones it** next to the other two repos, and not inside your work repo.

A good project repo explains itself to somebody who has not taken the class. In the `README.md`, say what the project does, show a main
result or plot near the top, say how to run it, and name everybody in the team.

{: .warning }
> Before you make a repository public, look at what is in it. Leave out API keys, your answers and grades, and data or code that is not yours to
> share. Deleting a file later does not remove it from the history.

{: .note }
> If your project repo is private, tell the instructor early, so that you can agree on how to have it graded.
