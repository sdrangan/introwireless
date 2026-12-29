# CLAUDE.md

Course material for Introduction to Wireless Communications (ECE-GY 6023, spring
2027). This repo is **public** and published whole at
`https://sdrangan.github.io/introwireless`. A push reaches students.

Full solutions, rubrics and question XML belong in the private `introwireless-soln`.
Never commit them here. Solution slides are public.

## Who the students are

Most are graduate students taking their first course in the area here. They
usually know the mathematics from undergraduate courses taught abstractly, but
have rarely seen the block diagram of a real transceiver, pulse shaping or
coding. So:

- Start from a physical system or a block diagram, then the mathematics.
- Introduce each block when a unit needs it.
- Simulate first in Sionna, then on the Pluto where a lab uses it. Same code.
- Python only. No MATLAB.

## Publishing

- GitHub Pages builds from the **root** of `main`, not from `docs/`, or `units/` is not
  published.
- Keep both `url` and `baseurl` in `_config.yml`. The portal builds slide links from
  them.
- A deck or figure has no front matter (no `---` block at the top), and no published
  file or folder name starts with `_`. Jekyll then copies it unchanged.
- **Permanent once students have links:** the course id, topic folder names, unit ids,
  qtags and slide ids.

## Layout

- `docs/course-plan.md`: the unit sequence, the reasons for it, and what is open.
- One topic name, everywhere: `units/multipath/` (slides), `docs/units/multipath/`
  (page), and unit id `multipath` in LLM Grader. **No unit numbers in folder names
  or ids**, because units get reordered. Numbers appear only in page titles,
  `nav_order` and the unit's display name.
- `assets/`: shared by the decks. `nyu.css` holds the colors and fonts, `deck.css` the slide
  layout, `deck.js` the equations, live figures and notes. `figure.css` and `figure.js` serve the small live figures, and `patterns.js` holds the antenna patterns. `llmgrader-question.js` is a copy from the
  llmgrader repo; replace it, never edit it.
- `introwireless/`: Python package for the labs.

## Slides

One folder per lecture under `units/`, holding `index.html` and its figures. Copy
`units/multipath/` to start a deck. The conventions come from
`plans/html_materials.md` in the llmgrader repo, which decides if they differ.

In `<head>`: `<title>`, `<meta name="description">`, `llmgrader:unit` (the topic) and
`llmgrader:portal`.

Each slide is a `<section>` with:

| On the slide | Rule |
|---|---|
| `id` | Required. Lower case with hyphens. Never changed or reused once pushed. |
| `data-kind` | Required: `concept`, `figure`, `question` or `solution`. |
| `data-describe` | Required with a figure. What it shows and what to notice, for someone who cannot see it. |
| `data-question` | `multipath/two-path-resolution`: the unit id, then the qtag in lower case with hyphens. On a question slide it goes on an empty `<div>`, which `llmgrader_fill_questions` fills. On a solution slide it goes on the `<section>`. |
| `data-question-link` | On an empty `<div>` of a question slide: the link and QR code. |
| `data-figure` | The figure file and the settings it opens with. The only place they are written. |
| `<aside class="notes">` | The spoken explanation. |

- **Style lives in `assets/`, never in a deck.** No `<style>` block in `index.html`. A new
  color goes in `nyu.css`; a new layout goes in `deck.css`. A figure links `nyu.css`.
- Above the heading, `<p class="kick">` names the section: `RF signals · Ports`.
- **Terse text, not sentences.** `Port condition: current in = current out`. Each bullet fits on
  one line at laptop size. The full explanation goes in the notes.
- A simple picture on every slide: inline SVG with `class="pic"`, `role="img"` and an
  `aria-label`.
- Phasors are RMS: `v_p(t) = \sqrt{2} Re{V e^{j2\pi ft}}`, so power is `|a|^2` with no factor of
  1/2. The subscript `p` marks a real passband signal.
- `Z_ref` is the reference impedance for a, b and S. `Z_0` is only ever the characteristic
  impedance of a line.
- A deck has an `outline` slide after the title, and a dark `section-<name>` slide opens each section.
- One heading per slide, first. It states the point, except on a solution slide,
  where it does not give the answer.
- Text and equations go in the HTML, not in JavaScript. Only the source reaches
  the tutor.
- Never copy a question's text into a slide by hand. Name it, then run
  `llmgrader_fill_questions <topic>` in `introwireless-soln`, which writes it in. Never
  edit between its markers. Run it with `--check` before pushing.
- Notes are public, and students' assistants read them. Put the common mistake on
  the solution slide, not the question slide.
- A solution slide follows its question slide, and is published with it. Nothing is held back:
  the slides are reused from year to year.
- A small figure can sit beside text: an `<iframe>` in a `.two` slide, with `figure.css` and `figure.js`.
- A very wide picture needs two drawings: `.flat`, and `.tall` for phones.
- A figure is a standalone HTML file with a `figure-settings` block. Every setting
  works from the query string. Its scripts are files in this repo, never from
  another site.

Before pushing, check the deck in a browser at laptop size and at phone width. When
LLM Grader's deck check is released, also run `llmgrader_validate units/<topic>`.

## Code and notation

`docs/conventions/index.md` is the course's notation, for students. Follow it, and add to it when a
unit brings a new convention.

- Show the formula in class. In code, use the library: SciPy's `Rotation`, and Sionna's
  `orientation`, `look_at` and `scene.wavelength`. Write a function by hand only if no library has it.
- Check a simulation against theory once, in one cell. Do not carry the hand calculation through
  the notebook.
- `Rotation.from_euler("ZYX", ...)`, in capitals. `"zyx"` is another rotation, and gives no error.
- Sionna's `orientation` is yaw, pitch, roll in radians, as plain Python numbers: `math.radians`,
  not `np.radians`.
- To add a demo or change its notebook, use the `add-demo` skill in `.claude/skills/`.

## Writing

Plain and short. US spelling. Say *planned* where something is not ready.
