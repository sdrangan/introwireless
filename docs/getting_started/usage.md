---
title: How to Use This Class
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 3
---

# How to Use This Class

* [View the slides](#view-the-slides)
* [Answer the questions](#answer-the-questions) on the portal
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
labs, on a software radio. You work in [your own repository](./repo.md), and submit a
link to it on the portal.
