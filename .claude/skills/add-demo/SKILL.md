---
name: add-demo
description: Add an in-class demo to the course site, or update one after its notebook changes. Use when asked to create, add, write or publish a demo or demo notebook, or whenever a notebook under demos/ is edited.
---

# Add or update a demo

A demo is a notebook, a page about it, and a copy of the notebook that can be read on the site. The
names below use `<name>` for the topic folder and `<notebook>` for the file. `antennas` is the example
to copy.

After editing an existing notebook, do steps 2, 3 and 6, and update the page if its text or pictures
changed.

1. **Write the notebook** at `demos/<name>/<notebook>.ipynb`.
   - Start with the title, the Colab badge, and a numbered list of what the student will do.
   - Only install Sionna inside `except ImportError`, just before the first cell that needs it.
   - Put a **Before you run it** question ahead of a result worth predicting.
   - End with a short "Try it" list.
   - Follow "Code and notation" in `CLAUDE.md`.

2. **Run it from top to bottom and save the outputs.** Read the numbers and look at every plot.

   ```bash
   jupyter nbconvert --to notebook --execute --inplace demos/<name>/<notebook>.ipynb
   ```

3. **Make the readable copy.** It does not update by itself.

   ```bash
   jupyter nbconvert --to html demos/<name>/<notebook>.ipynb --output-dir docs/demos/<name> --output notebook
   ```

4. **Write the page** `docs/demos/<name>/index.md`, with one or two plots in `images/`. It has three
   buttons: Colab, `./notebook.html`, and the source on GitHub. The site has no equation renderer, so
   write math in plain HTML.

5. **Link it, in three places:**
   - `materials.xml`: `<item id="<name>" unit="..."/>`, with the unit's exact `<name>` from
     `llmgrader_config.xml` in `introwireless-soln`. Without it, the next portal release fails.
   - `docs/demos/index.md`.
   - The Demos section of the unit page, `docs/units/<topic>/index.md`.

6. **Check.** In `introwireless-soln`, run `llmgrader_mcp_build`, then
   `llmgrader_mcp_build --materials`. The first must finish without an error, and the second must list
   the demo with its unit. A "Broken reference" to `notebook` is expected: the tool does not index the HTML
   copy.

7. **Show Sundeep the notebook and page.** A push reaches students, so push and merge only when he
   asks. The Colab link works only after the merge. Say so if it has not been tried in Colab.
