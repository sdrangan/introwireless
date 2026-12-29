---
title: Check and Submit
parent: "Lab 1: A Drone Antenna"
grand_parent: Labs
nav_order: 3
---

# Check and Submit

You submit one link, to your lab's folder on GitHub. The portal reads the files there and grades all four parts.
Run the commands on this page from the top of `introwireless-work`.

## 1. Check your code

```bash
llmgrader_lab check labs/drone-antenna
```

This runs `lab.py`, and marks each check `[ok]` or `[FIX]`. A failed check takes no points by itself, and passing
every check is not a full score. The grader also reads your code, your plots and your README.

So look at these yourself:

* Open the four plots. Each axis has a label, and each curve has a name.
* `README.md` has a section for each part, with the numbers and tables that the part asks for.
* `RUBRIC.md` says what earns points. You can ask your own AI to compare your work with it. That score is only an
  estimate.

## 2. Keep the run, and push it

```bash
llmgrader_lab copy_results labs/drone-antenna
git add labs/drone-antenna
git commit -m "Drone antenna lab"
git push
```

The first command copies your plots and the results of the checks from `results/` to `results_final/`. Your folder
on GitHub should then have:

```
labs/drone-antenna/
├── README.md
├── lab.py
└── results_final/
    ├── patterns.png
    ├── flight.png
    ├── link_up.png
    ├── link_track.png
    └── drone-antenna.json    # the results of the checks
```

The other files that you started with can stay there.

## 3. Get the link

```bash
llmgrader_lab check labs/drone-antenna --submit
```

This looks for missing files, work that is not pushed, and a private repository. When all is well, it prints your
link:

```
https://github.com/<your-username>/introwireless-work/tree/main/labs/drone-antenna
```

## 4. Grade it in the portal

You need an [API key](../../getting_started/setup.md#api-key-for-the-questions), as for the other questions.

1. Open the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless).
2. Select **File → Switch View → Grade**.
3. In the **Unit** menu, choose **Lab 1: A Drone Antenna**. In the **Question** menu, choose **Drone antenna**.
4. Leave **Part** at **All**.
5. Paste your link into the answer box, and press **Grade**. If a file is missing, the portal says which one before
   it grades. Choose **Cancel**, push the file, and try again.
6. Read the feedback. It gives the points for each part, and says what is missing.

**To improve your score,** change your work, repeat steps 1 and 2 of this page, and press **Grade** again. The link
stays the same, because the portal reads your latest push.

**To get feedback on one part before you finish the others,** check it with `--part 1`, push it, and choose its number
in the **Part** menu. The portal then asks only for that part's files. Choose **All** again for the grade that you
submit.

## 5. Submit on Gradescope (NYU students)

The due date is on Gradescope.

1. In the portal, select **File → Switch View → Dashboard**, and check your points for the lab.
2. Press **Download Submission**. You get a zip file.
3. Upload that file to the lab's assignment on [Gradescope](https://www.gradescope.com/).

Gradescope does not grade the lab again. It reads the score from the file.

## If something goes wrong

| What you see | What to do |
|---|---|
| `llmgrader_lab` is not found | Activate your [virtual environment](../../getting_started/setup.md#your-computer) |
| `changed since the last run`, or `out of date` | Repeat steps 1 and 2 of this page |
| `is private, or does not exist` | On GitHub, open the repository's **Settings**, and make it public under **Danger Zone** |
| `GitHub has commits that you do not` | Run `git pull`, then `git push` |

[Doing a Lab](https://sdrangan.github.io/llmgrader/docs/student/lab.html#if-something-goes-wrong) lists more.
