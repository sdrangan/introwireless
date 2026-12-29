---
title: Your Repository
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 2
---

# Your Repository

You do the labs and projects in a GitHub repository of your own. It sits next to the class's repository on your
computer:

| Repository | What it is | You |
|---|---|---|
| `introwireless` | The class: slides, demos, and the starting files of each lab | Read it, and do not edit it |
| `introwireless-work` | Your labs and projects | Write in it, and push it to GitHub |

To submit a lab, you give the grader a link to its folder in your repository. You can also upload the folder from your
computer.

## Create your repository on GitHub

1. **Create an account** at [github.com](https://github.com/), if you do not have one.

2. **Create the repository.** Select **+ → New repository**, and then:
   * Name it `introwireless-work`. Another name works too, but these pages use this one.
   * Choose **Public** or **Private**. Both work. For a private one, you
     [make a token once](https://sdrangan.github.io/llmgrader/docs/student/private.html), so that the portal can
     read it.
   * Turn on **Add README**.
   * Under **Add .gitignore**, choose **Python**.

{: .note }
> Anyone can read a public repository. Never put an API key, a password or personal information in it.
> Deleting the file later does not remove it from the history.

## Clone both repositories

You need [Git](https://git-scm.com/). In a terminal, make a folder for the class, and clone the two repositories
into it, side by side:

```bash
mkdir wireless
cd wireless
git clone https://github.com/sdrangan/introwireless.git
git clone https://github.com/<your-username>/introwireless-work.git
```

If you have not installed Python and the packages yet, do [that part of the set-up](./setup.md#your-computer) next.

## Where the labs and projects go

Each lab has a folder in `labs/`, with the same name in both repositories. Each project has a folder in `projects/`.

```
wireless/
├── .venv/                    # the packages, from the set-up
├── introwireless/            # the class
│   └── labs/
│       └── drone-antenna/    # the starting files of Lab 1
└── introwireless-work/       # yours
    ├── labs/
    │   └── drone-antenna/    # your Lab 1
    └── projects/
        └── my-project/       # a project
```

You do not make the lab folders yourself. For each lab, `llmgrader_lab start` makes the folder in your repository
and copies the starting files into it.

## Start a lab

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
   llmgrader_lab start ../introwireless/labs/drone-antenna
   ```

   The files are now in `introwireless-work/labs/drone-antenna`. Run all the lab commands from the top of your
   repository, with your [virtual environment](./setup.md#your-computer) active.

If we update a lab, run the same steps again. They never overwrite your work.

Then follow the lab's page, such as [Lab 1](../labs/drone-antenna/). Its last page explains
[how to submit](../labs/drone-antenna/submit.md).
