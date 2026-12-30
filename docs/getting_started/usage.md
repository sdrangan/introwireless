---
title: How to Use This Class
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 3
---

# How to Use This Class

* [View the slides](#view-the-slides)
* [Answer the questions](#answer-the-questions) on the portal
  or [in your own editor](#answer-in-your-own-editor)
* [Do a unit with Claude](#do-a-unit-with-claude)
* [Study with your own AI](#study-with-your-own-ai), connected to the class
* [Run the demos](#run-the-demos)
* [Do the labs](#do-the-labs)

## View the slides

Open the slides from the page of each [unit](../units/). They run in the browser.

* Move with the arrow keys, or swipe on a phone.
* Select **Notes** to read the spoken explanation of a slide. The slides are terse, so use the notes
  when you study on your own.
* Many figures are live. Move the sliders and see what changes.

## Answer the questions

The questions are on the
[LLM Grader portal](https://llmgrader-e6o7.onrender.com/c/introwireless). Write an answer, and an AI
model grades it and explains what is missing. You can revise and try again as often as you like.

You need an [API key](./setup.md#api-key-for-the-questions). See
[How to Answer and Grade Questions](https://sdrangan.github.io/llmgrader/docs/student/grade.html). NYU
students then
[submit the required questions on Gradescope](https://sdrangan.github.io/llmgrader/docs/student/dashboard.html).

### Answer in your own editor

You can also write your answers in files on your computer, and have them graded from the terminal. The grader and the cost
are the same. You need [your computer set up](./setup.md#your-computer), and
[your key in the terminal](./setup.md#use-your-key-in-the-terminal).

1. **Start the unit,** from the top of your own folder, `introwireless-work`:

   ```bash
   llmgrader_work start ../introwireless/units/free-space/problems
   ```

2. **Write your answers.** In `units/free-space/problems`, open `questions.html` to read the questions. There is a file
   for each answer, such as `power-in-a-beam.md`.

3. **Have one graded,** by its name:

   ```bash
   llmgrader_work grade units/free-space/problems power-in-a-beam
   ```

   Without a name, it grades everything that you have answered. It asks before each paid grade.

4. **Keep the grade that you want to count:**

   ```bash
   llmgrader_work copy_grades units/free-space/problems power-in-a-beam
   ```

   This copies it to the folder `grades_final`. The next time that you have the question graded, only the one in `grades` is replaced.

5. **Submit the required questions** (NYU students):

   ```bash
   llmgrader_work submit units/free-space/problems
   ```

   This writes `grades_final/submission.zip` in that folder. Upload it to [Gradescope](https://www.gradescope.com/).

Have all of a unit's required questions graded in the same place, on the page or from your files. The two do not share
their grades.

{: .warning }
> Do not push your answers or grades to a public repository, where your classmates could read them. You need no Git for them.

[Answering in Your Own Editor](https://sdrangan.github.io/llmgrader/docs/student/local.html) has more, such as how to
add an image.

## Do a unit with Claude

You can do all of that by talking to [Claude Code](https://claude.com/claude-code), on your computer or in the cloud. Open
[your own repository](./repo.md), and say, for example:

* *I would like to start the unit 1 problems.*
* *Which is the first required problem?*
* *I am stuck. How do I start?*
* *Before we grade it, what do you think of my answer?*
* *OK, grade it. Keep that grade.*
* *We are done. Make the submission.*

The portal still gives the grades, and each one is paid for with your key. What Claude says about your answer is only its own
view. You upload the zip to Gradescope yourself.

[Doing a Unit with Claude](https://sdrangan.github.io/llmgrader/docs/student/claude.html) has the details, and
[how to save your key in the cloud](https://sdrangan.github.io/llmgrader/docs/student/claude.html#in-the-cloud).

## Study with your own AI

You can connect an AI assistant, such as Claude, Gemini or GitHub Copilot, to the class. It then
answers from the actual slides, notes, demos and questions, not from what it remembers about wireless
in general. The connection uses the *Model Context Protocol* (MCP).

The address is:

```
https://llmgrader-e6o7.onrender.com/mcp
```

For example, in [Claude](https://claude.ai):

1. Open **Settings → Connectors**, and select **Add custom connector**.
2. Enter a name, such as `Intro to Wireless`, and paste the address above.
3. Leave **No sign-in** selected, and select **Add**. Claude warns that anyone with the address can use
   the connector. That is expected.
4. Start a new chat, and check that the connector is switched on.

For Gemini, VS Code and Claude Code, or if something goes wrong, see
[Studying with Your Own AI](https://sdrangan.github.io/llmgrader/docs/student/mcp.html).

The same address serves other classes, so name this one in your first message:

* *In Introduction to Wireless Communications, list the questions in Unit 1.*
* *Where do the slides explain antenna gain? Give me the link.*
* *Give me a hint for the mismatched load question, not the answer.*
* *Which demo shows how to turn an antenna in Sionna?*
* *Write me a similar problem, then check my answer.*

Nothing you do here is graded. Only answers on the portal count.

## Run the demos

Each [demo](../demos/) is a Python notebook that we go through in class. On its page, select
**Open in Google Colab** and run the cells in order. Then change something, and run it again.

To run them on your own computer, see
[Set-Up](./setup.md#your-computer).

## Do the labs

In the [labs](../labs/) you write the code yourself, first in simulation and then, for some
labs, on a software radio. You work in [your own repository](./repo.md), and have them
graded from the terminal or on the portal.
