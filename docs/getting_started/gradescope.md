---
title: Submitting on Gradescope
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 6
---

# Submitting on Gradescope

A grade on LLM Grader is not a submission. NYU students make a file with their grades, and upload it to
[Gradescope](https://www.gradescope.com/), where the due dates are.

## 1. Make the file

Make it in the place where you had the unit or lab graded:

| You worked | Do this | The file |
|---|---|---|
| [On the portal](./questions.md#on-the-portal) | Open the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless) in the same browser. Select **File → Switch View → Dashboard**, check your points, and press **Download Submission** | In your browser's downloads |
| [With an agent](./questions.md#in-your-repository-with-an-agent) | Say *Make the submission* | `grades_final/submission.zip`, in the unit's or lab's folder |
| [By hand](./questions.md#in-your-repository-by-hand) | Run `llmgrader_work submit`, as below | The same |
| [In a chat](./questions.md#in-a-chat) | A chat has no official grades. Answer in one of the other ways first | |

By hand, from the top of `introwireless-work`, for the Unit 1 problems:

```bash
llmgrader_work submit units/free-space/problems
```

For Lab 1:

```bash
llmgrader_work submit labs/drone-antenna
```

In your repository, only the grades that you copied to `grades_final/` go into the file.

## 2. Upload the file

1. Open the assignment on [Gradescope](https://www.gradescope.com/).
2. Upload the zip as it is. Do not unpack it or change it.
3. Check that the score is the one that you expect. Gradescope reads it from the file, and does not grade your work again.

If you improve your work later, make a new file and upload it again, for as long as the assignment is open.

Full instructions: [Submit on Gradescope](https://sdrangan.github.io/llmgrader/docs/student/dashboard.html)
