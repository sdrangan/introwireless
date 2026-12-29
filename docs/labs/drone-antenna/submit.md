---
title: Check and Submit
parent: "Lab 1: A Drone Antenna"
grand_parent: Labs
nav_order: 3
---

# Check and Submit

You submit your lab's folder once, and the portal grades all four parts. There are two ways:

* **A link to GitHub.** We recommend it. Your repository can be public or private.
* **An upload from your computer,** as a folder or a zip file.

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

## 2. Keep the run

```bash
llmgrader_lab copy_results labs/drone-antenna
```

This copies your plots and the results of the checks from `results/` to `results_final/`, which is graded. Your folder
should then have:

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

## 3. Get ready to submit

**With GitHub,** commit and push. Then check that everything is there:

```bash
git add labs/drone-antenna
git commit -m "Drone antenna lab"
git push
llmgrader_lab check labs/drone-antenna --submit
```

The last command looks for missing files and work that is not pushed. When all is well, it prints your link:

```
https://github.com/<your-username>/introwireless-work/tree/main/labs/drone-antenna
```

**With an upload,** check only the files:

```bash
llmgrader_lab check labs/drone-antenna --submit --upload
```

Push your work to GitHub all the same. It is your backup, and the portal does not keep the files that you upload.

## 4. Grade it in the portal

You need an [API key](../../getting_started/setup.md#api-key-for-the-questions), as for the other questions.

1. Open the [portal](https://llmgrader-e6o7.onrender.com/c/introwireless).
2. Select **File → Switch View → Grade**.
3. In the **Unit** menu, choose **Lab 1: A Drone Antenna**. In the **Question** menu, choose **Drone antenna**.
4. Leave **Part** at **All**.
5. Next to **Submit from**, choose how you submit:
   * **GitHub link:** for a public repository. Paste your link into the answer box.
   * **Private GitHub:** for a private one. The first time, [make a token on GitHub, and save it in the
     portal](https://sdrangan.github.io/llmgrader/docs/student/private.html). Then paste your link.
   * **Folder:** choose `labs/drone-antenna` in your `introwireless-work`. The page lists the files that it will send,
     and sends no others.
   * **Zip file:** choose a zip of that folder.
6. Press **Grade**. If a file is missing, the portal says which one before it grades. Choose **Cancel**, fix it, and
   try again.
7. Read the feedback. It gives the points for each part, and says what is missing.

{: .warning }
> A token is like a password. Save it only in the portal's Preferences. Never put it in a file of your repository, and
> never give it to an AI assistant.

**To improve your score,** change your work, repeat steps 1 to 3 of this page, and press **Grade** again. The link
stays the same, because the portal reads your latest push. If you upload, choose the folder or the zip again.

**To get feedback on one part before you finish the others,** check it with `--part 1`, and choose its number in the
**Part** menu when you submit. The portal then asks only for that part's files. Choose **All** again for the grade that you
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
| `changed since the last run`, or `out of date` | Repeat steps 1 to 3 of this page |
| `is private, or does not exist` | On GitHub, open the repository's **Settings**, and see if it is private. If so, choose **Private GitHub**, or upload the folder |
| `GitHub has commits that you do not` | Run `git pull`, then `git push` |

[Doing a Lab](https://sdrangan.github.io/llmgrader/docs/student/lab.html#if-something-goes-wrong) lists more.
