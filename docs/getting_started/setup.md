---
title: Set-Up
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 1
---

# Set-Up

You can start with a browser. The labs also need Python and Git on your computer, so install those
before the first lab.

| To use | You need |
|---|---|
| Slides | A browser |
| Questions | A browser, and an [API key](#api-key-for-the-questions) to have your answers graded |
| Demos | A Google account, for Google Colab, or [your computer](#your-computer) |
| Labs | [Your work repo](./repo.md) and [your computer](#your-computer) |
| The project | [Your team's project repo](./repo.md#your-project-repo) and [your computer](#your-computer) |
| Submitting assignments | [Gradescope](#gradescope-nyu-students), for NYU students only |

## API key for the questions

An AI model from OpenAI or Anthropic grades your answers, and you need a key from one of them. The
[LLM Grader student guide](https://sdrangan.github.io/llmgrader/docs/student/) shows
[how to get a key](https://sdrangan.github.io/llmgrader/docs/student/openai.html). You pay the company
for what you use, and the cost is typically low.

On the portal's page, you save your key in the browser. To have your work graded from your own files, you also
[save it on your computer](./repo.md#save-your-api-key), once that is set up.

Never put a key in a file of a repository, or in a chat with an AI assistant.

## Gradescope (NYU students)

If you are taking the class at NYU, you also need access to the course on
[Gradescope](https://www.gradescope.com/). [Submitting on Gradescope](./gradescope.md) shows how to submit.

## Your computer

For the demos, labs and projects on your own computer, install these. You do not need a GPU.

* [Git](https://git-scm.com/)
* [Python](https://www.python.org/downloads/) 3.10 or later
* [VS Code](https://code.visualstudio.com/), which we [recommend for the labs](./questions.md#labs)
* An AI agent in VS Code, if you want one: Claude Code, GitHub Copilot or Codex

## Next: your repositories
{: #next-your-repository }

You do the questions and labs in a GitHub repository of your own, your *work repo*. [Set Up Your Repositories](./repo.md) shows how to make
it. Then you, or your agent, [set up Python and the packages](./repo.md#set-up-your-computer) next to it.
