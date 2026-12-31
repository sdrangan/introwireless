---
title: Questions and Labs
parent: Getting Started
grand_parent: Introduction to Wireless
nav_order: 4
---

# Questions and Labs

An AI model grades your answers, and says what is missing. You can revise and try again as often as you like. There are
four ways to work:

| | [Portal](#on-the-portal) | [Work repo + agent](#in-your-repository-with-an-agent) | [Work repo](#in-your-repository-by-hand) | [Chat](#in-a-chat) |
|---|---|---|---|---|
| **What it is** | Answer in a box on the class's web page | Answer in files, by asking an agent such as Claude Code, GitHub Copilot or Codex | The same files, but you type the commands | Discuss the class with Claude, ChatGPT or another assistant that can read it |
| **Set-up** | An [API key](./setup.md#api-key-for-the-questions) | [Your work repo](./repo.md), an agent, and an API key. The agent does part of the set-up | [Your work repo](./repo.md), [Python and the packages](./repo.md#set-up-your-computer), and an API key | Connect the assistant to the class. No API key |
| **Official grades** | Yes | Yes | Yes | **No**, only practice estimates |
| **File for Gradescope** | Yes | Yes | Yes | **No** |
| **Your work is kept in** | That one browser | Your work repo | Your work repo | The chat |
| **Labs** | Hand in files that you made on your computer | Yes, best [in VS Code](#labs) | Yes | Discussion only |
| **Good for** | A first try, short answers | Most of the class | Long answers and labs, in your own editor | Understanding a problem, studying for an exam |

The grader is the same in the first three, and so is the cost of a grade. To try it now, use the portal. For the whole
class, we suggest your work repo with an agent. For the labs, open it in [VS Code](#labs), since you write the code
yourself.

{: .warning }
> **Use one place for the grades of a unit.** Grades from the portal's page and grades from your work repo are not
> combined. With an agent or by hand makes no difference: both use the same files.

## On the portal

1. Open the class's portal: <https://llmgrader-e6o7.onrender.com/c/introwireless>
2. Save your [API key](./setup.md#api-key-for-the-questions) there, once.
3. Choose a unit, such as **Unit 1: Free Space Propagation**, and a question. A `*` marks a required one.
4. Write your answer, and press **Grade**.

Full instructions: [Do a Unit on the Portal](https://sdrangan.github.io/llmgrader/docs/student/grade.html)

## In your work repo, with an agent
{: #in-your-repository-with-an-agent }

1. Make your work repo, `introwireless-work`, as in [Make your work repo](./repo.md#create-your-repository-on-github). It
   already has the files that tell the agent about this class.
2. Open it in the agent that you have:
   * **In VS Code, on your computer:** clone it, and open its own folder, with Claude Code, GitHub Copilot (in Agent mode) or
     Codex. This is the best way to do [a lab](#labs).
   * **In the cloud:** with Claude Code, at [claude.ai/code](https://claude.ai/code). There is nothing to install, and it works
     from any computer. It suits the problems, where you mostly discuss and write short answers. In the cloud versions of
     Copilot and Codex you can't save your key, so have your work graded on your computer.
3. Say what you want, for example:
   * *I would like to start the unit 1 problems.*
   * *I am stuck. How do I start?*
   * *Grade it. Keep that grade.*
   * *Start lab 1.*
   * *We are done. Make the submission.*

The agent gets the course repo and the tool for you. What it says about your answer is only its own view: the
portal gives the grade, and each one is paid for with your key.

**Never paste your key into the chat.** On your computer, ask the agent to run `set_key`, and a window opens for it. In
Claude Code in the cloud, the key goes in the settings of
[your cloud environment](https://sdrangan.github.io/llmgrader/docs/student/claude.html#in-the-cloud). The host to enter
there is `llmgrader-e6o7.onrender.com`.

Full instructions: [Do a Unit with an Agent](https://sdrangan.github.io/llmgrader/docs/student/claude.html)

## In your work repo, by hand
{: #in-your-repository-by-hand }

You need [both repos, the packages](./repo.md#by-hand) and
[your key](./repo.md#save-your-api-key) on your computer. Run the commands from the top of
your work repo, `introwireless-work`. For Unit 1:

```bash
llmgrader_work start ../introwireless/units/free-space/problems
```

Open `questions.html` in `units/free-space/problems` to read the questions, and write each answer in its file, such as
`power-in-a-beam.md`. Then have one graded, and keep the grade that you want to count:

```bash
llmgrader_work grade units/free-space/problems power-in-a-beam
llmgrader_work copy_grades units/free-space/problems power-in-a-beam
```

When the required questions are done, make the file for Gradescope:

```bash
llmgrader_work submit units/free-space/problems
```

Full instructions: [Do a Unit by Hand](https://sdrangan.github.io/llmgrader/docs/student/local.html)

## In a chat

Connect an assistant, such as Claude, ChatGPT or Gemini, to the class. It then answers from the actual slides, notes,
demos and questions. The address is:

```
https://llmgrader-e6o7.onrender.com/mcp
```

The same address serves other classes, so name this one in your first message:

* *In Introduction to Wireless Communications, list the questions in Unit 1.*
* *Where do the slides explain antenna gain? Give me the link.*
* *Give me a hint for the mismatched load question, not the answer.*

A score in a chat is only an estimate, and does not count.

Full instructions, for each assistant: [Studying with Your Own AI](https://sdrangan.github.io/llmgrader/docs/student/mcp.html)

## Labs

**We recommend [VS Code](https://code.visualstudio.com/) on your computer,** with or without an agent. In a lab you write
and change the code yourself. In VS Code you have the files, the plots and a debugger in front of you, and the agent beside
them. You edit a line, run the step, and ask about what you see.

1. Do [the set-up on your computer](./repo.md#set-up-your-computer), once.
2. In VS Code, open the folder of your work repo, `introwireless-work`.
3. [Choose the class's Python](./debug.md#choose-the-classs-python), in `wireless/.venv`.
4. Tell your agent *Start lab 1*, or type the commands on the lab's page.
5. Press F5 to run a step, stop in your code and look at your variables: [Run and Debug a Lab](./debug.md).

A lab also works in a cloud session, such as [claude.ai/code](https://claude.ai/code). But there you describe each change in the chat, and the
agent makes it for you. That is an awkward way to write code, so use it when you can't use your own computer.

Each [lab](../labs/) has its own pages, with the commands and how to submit it. Start with
[Lab 1](../labs/drone-antenna/).

## When you are done

NYU students then [submit on Gradescope](./gradescope.md). A grade is not a submission.
