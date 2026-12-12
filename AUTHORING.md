# Authoring guide: how to add a lesson or a course

This file is for any writer, human or AI (ChatGPT, Claude, …), who adds teaching
content to this repository. Read it fully before writing. The importer validates bundle and lesson syntax. Teaching quality, factual
accuracy and the use of sources require editorial review.

The website is <https://tahamohamadi.ir/fa/education/>. Lessons are bilingual:
Persian (`fa`) first, English (`en`) second.

---

## 0. The short version

1. Find the course folder: `courses/<course-slug>/`.
2. Open the chapter file the lesson belongs to in `courses/<course-slug>/chapters/`.
3. Add the lesson at the right place in that file (lesson order in the file is the
   order on the site). Use the template in section 6.
4. If the lesson uses new terms, add them to `courses/<course-slug>/glossary.lmd`.
5. Run `python scripts/lmdkit.py check`. Fix every `ERROR`.
6. Commit on a new branch and open a pull request. Say which lessons you added.

A new chapter is a new file in `chapters/` and a new line in `course.json` → `files`.
A new course is a new folder with `course.json`, `chapters/` and `glossary.lmd`.

---

## 1. Repository layout

```text
courses/
  <course-slug>/
    course.json          course titles, description, source book, file order
    chapters/
      00-ch0.lmd         one chapter per file (a complete LMD bundle)
      01-ch1.lmd
      …
    glossary.lmd         the course glossary (a bundle with one glossary block)
scripts/lmdkit.py        check / build / outline
dist/                    build output (not committed)
```

Each `.lmd` file is a **complete bundle** on its own: it starts with the
`@@@ bundle` header, so any single file can be imported into the site by itself.
`python scripts/lmdkit.py build <course-slug>` joins all files listed in
`course.json` into `dist/<course-slug>.bundle.lmd`.

`course.json`:

```json
{
  "slug": "elementary-linear-algebra",
  "locales": ["fa", "en"],
  "title": { "fa": "…", "en": "…" },
  "description": { "fa": "…", "en": "…" },
  "level": "beginner",
  "kind": "study",
  "source": { "title": "…", "authors": "…", "edition": "…" },
  "files": ["chapters/00-ch0.lmd", "…", "glossary.lmd"]
}
```

`files` lists every content file, in order. A file not listed is not imported.

---

## 2. Bundle structure

A bundle is plain UTF-8 text made of headers. A header opens with a line
`@@@ <type>` and closes with a line that is exactly `@@@`. Between them is YAML.

```text
@@@ bundle
version: 2
course: elementary-linear-algebra
@@@
@@@ chapter
slug: ch3
position: 3
source_ref: "Larson 8e, Ch. 3"
@@@
@@@ fa
title: دترمینان‌ها
summary: "یک جملهٔ کوتاه"
@@@
@@@ en
title: Determinants
summary: "One short sentence"
@@@
@@@ lesson
slug: cofactor-expansion
chapter: ch3
minutes: 25
source_ref: "§3.1"
concepts: [determinant, cofactor]
requires: [det-2x2]
@@@
@@@ fa
title: بسط کوفاکتوری
summary: "…"
objectives:
  - "…"
@@@
…Persian lesson body…
@@@ en
title: Cofactor expansion
summary: "…"
objectives:
  - "…"
@@@
…English lesson body…
```

Rules:

- `@@@ bundle` comes once, first. `version` is `2`; `course` is the course slug.
- `@@@ chapter`: `slug`, `position` (integer, chapter order), optional `source_ref`.
  Then `@@@ fa` and `@@@ en` with `title` and optional `summary`. Chapters have no body.
- `@@@ lesson`: `slug`, `chapter`, optional `kind`, `minutes`, `source_ref`,
  `concepts`, `requires`. Then `@@@ fa` and `@@@ en`, each followed by its body.
  - `kind`: `lesson` (default, omit it), `review` (chapter review), `exam`
    (chapter test: a run of quizzes the site turns into a scored exam), `lab`.
  - `concepts`: 2–5 slugs of the main ideas. Reuse glossary slugs when they exist; a new slug needs a new term in `glossary.lmd` (fa, en, def_fa, def_en). The chapter x-ray shows each concept by its glossary term.
  - `requires`: slugs of lessons in this course a reader should finish first.
    They may be in another chapter file. Every slug must exist in the course.
- Slugs: lowercase Latin letters, digits and single dashes (`row-echelon-form`).
  A lesson slug is unique in the whole course. Never rename a published slug:
  the URL and readers' saved progress hang on it.
- A lesson appearing in a chapter file that already exists on the site is
  **updated** when imported; a new slug is **created**.

---

## 3. Persian and English bodies must match

The two bodies of a lesson are the same lesson in two languages. The importer
compares them:

- Same number of `##` steps, in the same order.
- Same boxes (`:::name`), in the same order.
- Same fences (`quiz`, `cards`, `widget`, `diagram`, `derive`, `chart`,
  `conceptmap`) with the **same `id`**, in the same order.

**Language-neutral data** (answers, numbers, matrices) is written once, in the
Persian fence. In the English fence write `id` plus only the translatable fields;
everything else is copied from Persian on import. If you repeat a neutral field in
English it must be identical, or the import fails (`NEUTRAL_MISMATCH`).

| fence | write in English (translatable) | taken from Persian (neutral) |
|---|---|---|
| `quiz` | `prompt`, `choices`, `explain`, `hint`, `feedback`, `model_answer`, `rubric`, `labels`, `items`, `left`, `right`, `bins`, `lines` | `type`, `answer`, `tol`, `points`, `tags`, `review`, `draw_on`, `tex`, … |
| `cards` (each card, by `id`) | `q`, `a` | `kind` |
| `widget <name>` | `caption`, `alt`, `labels`, `presets`, `prompt`, `fns[].label`, `items[].text`, `regions`, `arrows`, `questions`, `components[].label`, `symbols[].text` | everything else (numbers, geometry, matrices, answers, `params`, `time`) |
| `diagram` | `caption`, `alt`, and per item `label` / `text` (same item order) | geometry |
| `chart` | `caption`, `alt`, `x`, series `name` | series `values` |
| `derive` | write the full `steps` (`tex` + `note`) in both | — |
| `conceptmap` | `nodes[].label` (same node order) | `nodes[].id`, `edges` |

Fence ids are unique in the whole course, per language. Pattern:
`ch<chapter>-l<lesson>-<kind><n>`, for example `ch3-l02-q1` (quiz),
`ch3-l02-s1` (stage widget), `ch3-l02-d1` (derive), `ch3-l02-c1` (cards),
`ch3-l02-p1` (predict quiz). Look at the ids already used in the chapter file and
continue the numbering.

---

## 4. Lesson body syntax (LMD)

LMD is Markdown with a few additions. **No raw HTML and no single `#` headings.**

### 4.1 Steps

Each `## Heading` starts a step. The site shows a lesson one step at a time.
Text before the first `##` is the lesson intro.

### 4.2 Math

KaTeX LaTeX: inline `$…$`, display `$$…$$`. In YAML fences, inside double quotes,
double every backslash (`"\\det A"`). In single quotes or in plain Markdown, write
it once (`$\det A$`).

- `\hl{…}` highlights part of a formula.
- `\cl{name}{…}` colours a part. Names: `u i x a` → colour 1, `v j y b` → 2,
  `w det p` → 3, `z r e` → 4; or a number `1`–`4`.

### 4.3 Inline directives

- `:en[Vector space]`: an English word inside Persian text (keeps direction right).
- `:term[پایه]{id=basis}`: links a word to the glossary entry `basis`, with its
  definition as a tooltip. Without `{id=…}` the id is the text, lower-cased with dashes.

### 4.4 Boxes (container directives)

```text
:::definition[Title]
Text…
:::
```

Allowed boxes: `intuition`, `definition`, `theorem`, `proof`, `example`,
`pitfall`, `note`, `summary`, `xray`, `feynman`, `stage`, `depth`, `level`,
`exercise`, `hint`, `solution`, `predict`, `reveal`.

A box inside a box: the **outer** one has one more colon.

```text
::::example[A 3×3 determinant]
Compute …
:::solution
1. First step …
2. Second step …
:::
::::
```

- `:::stage` holds a widget (or a diagram). The site pins it beside the text.
- `::::depth` holds `:::level[Intuitive]`, `:::level[Rigorous]`, `:::level[Analogy]`:
  the reader picks how deep to read.
- `::::exercise[…]`: one quiz, then 2–3 `:::hint` boxes (each more direct), then
  `:::solution`.
- `:::solution` in an example: a numbered list of steps (the site reveals them one by one).
- Predict box (the reader guesses before learning):

  ```text
  :::predict[If we swap two columns, what happens to the determinant?]
  ```quiz
  id: ch3-l01-p1
  type: mcq
  choices: ["It stays the same", "It changes sign", "It becomes zero"]
  answer: 1
  ```

  :::reveal
  The explanation shown after the guess.
  :::
  :::
  ```

  (In the English body the quiz has only `id` and `choices`.)

Do not use `::figure`: images need an upload on the site first.

### 4.5 Quizzes

```quiz
id: ch3-l02-q1
type: mcq
prompt: "Question text with $math$"
choices: ["first", "second", "third"]
answer: 1
explain: "Shown after a correct answer"
hint: "Shown after two wrong answers"
tags: [cofactor]
```

`answer` indices start at 0. Types:

| type | fields | `answer` |
|---|---|---|
| `mcq` | `choices` | index |
| `multi` | `choices` | list of indices |
| `tf` | — | `true` / `false` |
| `numeric` | `tol` (optional) | number |
| `vector` | `tol` (optional) | list of numbers |
| `matrix` | `tol` (optional) | list of rows |
| `order` | `items` | the item indices in the right order (each once) |
| `match` | `left`, `right` | `[[leftIndex, rightIndex], …]`, one pair per left item |
| `sort` | `bins`, `items` | a bin index for each item |
| `spot` | `lines` (a worked solution, one step per line), `feedback: {"2": "why"}` | index of the wrong line |
| `fill` | `tex` with one `\square` per blank | list of values, one per `\square` |
| `text` | `model_answer`, `rubric` (optional) | — (self-checked) |

Optional on any quiz: `points`, `tags`, `draw_on: <stage widget id>` (draws the
answer on that stage), `feedback` (per choice), `review`.

### 4.6 Review cards

```cards
- id: ch3-l02-c1
  kind: why
  q: "Why does a row of zeros give $\\det A=0$?"
  a: "Expand along that row: every term has a zero factor."
- id: ch3-l02-c2
  kind: cloze
  q: "The cofactor is $C_{ij}=(-1)^{i+j}{{M_{ij}}}$."
- id: ch3-l02-c3
  kind: apply
  q: "…"
  a: "…"
```

Each card needs `id` and `q`, plus `a` or a `{{cloze}}` in `q`. Kinds: `why`,
`cloze`, `apply`. Cards feed the site's spaced-review page.

### 4.7 Widgets (interactive scenes)

Put each widget inside `:::stage … :::`. Every widget needs `id` and `caption` or `alt`.
The site renders these:

```widget vectors
id: ch4-l1-s1
u: [2, 1]
v: [-1, 2]
c: [1, 1]
caption: "Drag the sliders for c₁ and c₂"
```

```widget lines
id: ch1-l1-s1
eqs:
  - [1, 1, 3]     # x + y = 3   (a, b, c) means ax + by = c
  - [1, -1, 1]
caption: "…"
```

```widget rowops
id: ch1-l3-s1
matrix: [[1, 2, 3], [2, 5, 8]]
augment: true          # last column is the right-hand side
goal: rref             # ref | rref | det | none
script: ["add 2 1 -2", "add 1 2 -2"]   # optional guided moves, rows 1-based:
                                         #   swap i j    Ri <-> Rj
                                         #   scale i k   Ri <- k·Ri   (k may be 1/3)
                                         #   add i j k   Ri <- Ri + k·Rj
caption: "…"
```

```widget matrix2d
id: ch3-l1-s1
matrix: [[2, 1], [0, 1]]
editable: true
show: [grid, unit-square, basis, det]
presets:
  - { label: "Shear", matrix: [[1, 1], [0, 1]] }
  - { label: "Reflect", matrix: [[0, 1], [1, 0]] }
goal: { matrix: [[1, 0], [0, -1]], tol: 0.01 }   # optional challenge
caption: "…"
```

```widget matmul
id: ch2-l1-s1
a: [[1, -2], [3, 0]]
b: [[5, 1], [1/2, 2]]
names: [A, B]          # optional
fill: false            # true: the reader types every entry of AB (a small game)
compose: true          # 2×2 only: also show B, then A, then AB acting on the plane
caption: "Click an entry of AB to see its row × column"
```

```widget cofactor
id: ch3-l2-s1
matrix: [[1, 2, 0], [3, -1, 2], [0, 1, 4]]
along: best            # best (most zeros) | r1 … r4 | c1 … c4
caption: "Pick a row or column to expand along"
```

```widget planes3d
id: ch1-l1-s3
planes: [[1, 1, 1, 6], [1, -1, 0, 0], [0, 1, -1, d]]   # (a, b, c, d) means ax + by + cz = d
box: 5                 # optional half-size of the cube
caption: "Rotate the view; the status line says one point, a line, a plane or none"
```

A coefficient may be a page variable (here `d`, see below). The reader rotates the
view with sliders or by dragging.

```widget plot
id: ch2-l4-s1
fns: ["a*x^2 + b", { f: "x", label: "y = x" }]    # 1–4 functions of x
params: { a: [-2, 2, 0.5, 1], b: [-3, 3, 1, 0] }   # name: [min, max, step, default]
x: [-4, 4]
y: [-3, 6]             # optional; chosen from the functions when absent
points: [[1, "a+b", "P"]]                          # x, y (expressions allowed), label
shade: { fn: 0, from: 0, to: 1 }                   # optional area under fns[0]
trace: { fn: 0, var: a }                           # optional draggable point; var is a param
caption: "…"
alt: "…"
```

```widget scene
id: ch4-l01-s1
w: 420
h: 220
params: { n: [1, 50, 1, 16] }                       # optional sliders
labels: { n: "Number of sources N" }                # slider labels (translated in en)
time: { period: 6, still: 0.1 }                     # optional looping clock t in [0, 1); still is the static frame
items:
  - { line: [20, 110, 400, 110], c: "line", w: 1 }
  - { curve: { x: "20+380*u", y: "110-(6+n)*sin(2*pi*(2*u-3*t))", u: [0, 1] }, c: 3, w: 2.5 }
  - { circle: ["20+380*t", 110, 6], fill: 2 }
  - { rect: [20, 170, "6*n", 14], fill: 3, r: 4 }
  - { text: [210, 205, "Amplitude = {n|0}"], size: 13, fill: "ink", bold: true }
caption: "Move the slider or press play to see how amplitude grows with $N$."
alt: "Animated sine wave with a slider controlling its amplitude and a live bar below."
```

`scene` draws a parametric SVG driven by `params` and an optional looping clock `t` (with a play button and a meaningful `still` frame when motion is off). Supported shapes: `rect`, `circle`, `ellipse`, `line`, `poly`, `curve` (parameter `u`), `text` (supports live `{expr|digits}` placeholders), and `g`. In the English half write `id`, `caption`, `alt`, `labels`, and only the `items` entries that carry visible text (keeping the same item order). Good reference: `courses/cognitive-neuroscience/chapters/04-ch4.lmd`.

```widget formula
id: ch2-l4-s2
tex: 'y = \var{a}x^2 + \var{b}'        # \var{name} shows the live value
symbols: [{ tex: a, text: "how steep" }, { tex: b, text: "vertical shift" }]
```

```widget hotspot
id: ch4-l2-h1
prompt: "Tap the tip of u + v"
diagram: { view: [-1, 5, -1, 4], items: [{ vector: [3, 1], label: u }] }  # or media: <media key>
regions:
  - { id: tip, rect: [70, 20, 15, 15], label: "tip of u + v" }   # x, y, w, h in % of the figure
  - { id: tail, poly: [[10, 80], [20, 80], [15, 90]] }           # polygon in %
answer: tip            # one id, or a list
```

A hotspot is graded like a quiz and counts toward the lesson's quizzes.

For brains, EEG and neurons there are three more widgets. You name things; the
site draws them.

```widget brainmap
id: ch3-l1-s1
view: lateral          # lateral (left side, front on the left) | medial (midline cut) | eeg1020 (head from above)
mode: explore          # explore: tap a region to read its note | quiz: find each region in turn
regions:               # ids from the atlas below; label is required except in eeg1020
  - { id: occipital, label: "Occipital lobe", note: "vision" }
  - { id: v1, label: "V1" }
  - { id: it, label: "IT" }   # in eeg1020 a bare id such as `- C3` is enough
arrows:                # optional, between region ids
  - { from: v1, to: it, label: "what" }
questions:             # quiz mode: asked one at a time
  - { prompt: "Where does vision start?", answer: v1 }   # answer: one id or a list
caption: "…"
```

Atlas ids:

- `lateral`: `frontal parietal temporal occipital cerebellum brainstem prefrontal motor somatosensory broca a1 wernicke ppc v1 it`
  (`a1` primary auditory cortex, `ppc` posterior parietal cortex, `v1` primary visual cortex, `it` inferior temporal cortex).
- `medial`: `frontal parietal temporal occipital cerebellum brainstem prefrontal cingulate corpus-callosum thalamus hypothalamus amygdala hippocampus v1 reticular`.
- `eeg1020`: `Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2 A1 A2`; the old names `T3 T4 T5 T6` mean `T7 T8 P7 P8`.
  With no `regions`, every site except the ear references A1/A2 is shown.

- `eye` (horizontal section, light from the left): `cornea aqueous iris pupil lens ciliary vitreous retina fovea choroid sclera optic-nerve`.
- `ear` (section, outer ear on the left): `pinna canal eardrum malleus incus stapes middle-ear vestibule canals cochlea nerve eustachian`.
- `pathway` (visual pathway seen from below, eyes at the top): `retina optic-nerve chiasm optic-tract lgn colliculus radiation v1`.
- `deep` (an exploded side view: the lobes lifted off the structures inside): `frontal parietal occipital temporal corpus-callosum thalamus hypothalamus pituitary amygdala hippocampus midbrain pons medulla cerebellum`.
  It is drawn pulled apart; with `explode: true` it starts whole, comes apart as it scrolls into view, and its button puts it back together.
  In `eye`, `ear`, `pathway` and `deep` every part is drawn; parts you don't list stay faint and can't be tapped.

Motion options (all optional; the figure is complete without them, and nothing
plays by itself for readers who ask for reduced motion):

- `explode: true` adds a button that pulls the parts apart (`lateral`, `medial`, `eye`, `ear`, `deep`; sub-areas move with their lobe).
- `flow: true` sends signals along the arrows, stage by stage (an arrow that starts where another ends goes next); in `pathway` they run along each eye's fibres and cross at the chiasm.
- `model3d: true` (`deep` only) adds a button that opens a 3D model of the lobes and brainstem: the reader turns it, pulls it apart with the explode button and taps a lobe (quiz and notes work as in the drawing). It loads only when asked; the credit line for the model shows under it.
- `measure: true` (`eeg1020` only) draws the 10% / 20% measuring lines from nasion to inion and ear to ear, then brings in the sites.

A brainmap in quiz mode is graded like a quiz. In quiz mode the region names stay
hidden until each one is found.

```widget signal
id: ch4-l3-s1
components:            # 1–6 sines: f in Hz (0–120), a amplitude, optional phase and label
  - { f: 10, a: 2, label: "alpha" }
  - { f: 20, a: 1 }
noise: 0.3             # optional random noise (same every time)
duration: 2            # seconds shown, 0.5–4 (default 2)
view: both             # time | spectrum | both
bands: true            # shade δ θ α β γ on the spectrum and name the strongest band
filter: none           # none | delta | theta | alpha | beta | gamma | notch | lowpass | highpass
cutoff: 30             # Hz, for lowpass and highpass
line: 50               # mains frequency for the hum artifact and the notch, 50 or 60
artifacts: [blink, line, muscle]   # optional; the reader can switch each off
sampling: 12           # optional: sample at this rate and show the alias
controls: [amps, filter, artifacts]  # amps freqs noise filter artifacts sampling
caption: "…"
```

Frequencies must stay below half the trace's rate (128 Hz at 2 s, 64 Hz at 4 s).
With `sampling`, the status line says what each component above half the
sampling rate looks like (10 Hz sampled at 12 Hz looks like 2 Hz).
`sweep: true` plays the trace like an EEG monitor, with a moving cursor.
`stack: true` draws each sine on its own row above their sum; playing it adds
them one at a time.

```widget lif
id: ch4-l5-s1
current: 2             # input current in nA
range: [0, 4]          # slider range for the current
tau: 10                # membrane time constant, ms
r: 10                  # resistance, MΩ (R·I is in mV)
vrest: -70             # mV; also vth: -55, vreset: -75, refractory: 2 (ms)
duration: 200          # ms shown
input: constant        # constant | step (on for the middle half)
noise: 0               # optional membrane noise, mV
fi: true               # also draw the firing rate against the current
controls: [current, tau]   # current tau threshold noise
caption: "…"
```

The status line gives the spike count and rate, or, below threshold, the voltage
the neuron settles at and the smallest current that makes it fire. A play
button replays the run slowly; a small neuron drawing fires on each spike.

```widget erp
id: ch4-l4-s2
trials: 200            # 2–400 trials, each the response plus ongoing EEG
noise: 10              # size of the ongoing EEG, µV
peaks:                 # optional; default P1, N1, P3
  - { t: 100, a: -3, w: 18, label: N1 }   # t ms after the stimulus, a µV, w width in ms
  - { t: 300, a: 5, w: 42, label: P3 }
start: 200             # trials averaged in the figure before playing (default all)
caption: "…"
```

The plot shows a few single trials faintly, the true response dashed and the
average bold. Playing it averages 1, 2, 4 … trials; a slider sets the number,
and the status line gives the remaining noise (about 1/√n of one trial's).
Peak labels are drawn as written (keep them language-neutral, such as P3).

#### Page variables

Inside prose, `:num[3]{#k min=1 max=5 step=1}` is a number the reader can drag
(or type into). `:out{e="k*k" digits=2}` shows a value computed from it.
Plot `params` are page variables too. Every variable has one name for the whole
lesson and must be declared before it is used.

Expressions allow numbers, variable names, `+ - * / ^`, brackets, the
functions `abs sqrt round floor ceil sin cos tan exp log min max` and the
constants `pi`, `e`. Don't name a variable `x`, `pi` or `e`.

In the English bundle half write only the text: `caption`, `alt`, `prompt`,
`fns[].label`, `regions[].label`, `regions[].note`, `arrows[].label`,
`questions[].prompt`, `components[].label`, `symbols[].text`. Numbers,
expressions, ids and answers come from the Persian half; list items stay in
the same order.

Any other widget name is accepted by the importer but not drawn. Don't use it.

### 4.8 Static figures: `diagram`

```diagram
id: ch4-l2-g1
view: [-1, 5, -1, 4]          # xmin, xmax, ymin, ymax
items:
  - { grid: 1 }
  - { axis: true }
  - { vector: [3, 1], sym: u, label: "u" }
  - { vector: [1, 2], from: [3, 1], sym: v, label: "v", dash: true }
  - { point: [4, 3], label: "u+v", color: 3 }
  - { segment: [[0, 0], [4, 3]] }
  - { line: [1, -1, 0] }                     # ax + by = c
  - { polygon: [[0,0],[3,1],[4,3],[1,2]], fill: 2, opacity: 0.15 }
  - { circle: [0, 0], r: 1 }
  - { arc: [0, 0], a: 0, b: 0.6, r: 0.6 }    # angle a→b in radians
  - { text: "θ", at: [0.8, 0.3] }
alt: "The parallelogram rule for u + v"
caption: "…"
```

Colours come from `sym` (as in `\cl`) or `color: 1–4`.

### 4.9 Step-by-step derivation: `derive`

```derive
id: ch3-l02-d1
steps:
  - tex: "\\det A = a_{11}C_{11}+a_{12}C_{12}+a_{13}C_{13}"
    note: "Expand along row 1"
  - tex: "= \\hl{-30}"
    note: "Add the terms"
```

The reader steps through it line by line. Write full `steps` in both languages.

### 4.10 Python lab: `pylab`

The site renders `pylab` as an interactive in-browser Python editor (isolated Pyodide runner when `PUBLIC_LAB_ORIGIN` is configured) and as readable code plus reference output when JavaScript is off. Use it whenever running a short numerical experiment, simulation, or algorithm genuinely deepens understanding (especially in Numerical Methods, Statistics, Optimization, Discrete Mathematics, and Information Theory).

```pylab
id: ch3-l02-py1
title: "Sum of squares"
caption: "Predict the result before you run it."
timeout: 5
code: |
  total = sum(k * k for k in range(1, 4))
  print(total)
output: |
  14
```

| Field | Required | Rule | Translated |
|---|---|---|---|
| `id` | yes | unique in the lesson | no |
| `title` | yes | text | yes |
| `caption` | no | text | yes |
| `code` | yes | standard library only, at most 4000 characters, English comments | no |
| `output` | yes | exactly what the code prints | no |
| `timeout` | no | 1 to 30 seconds, default 10 | no |

The English fence holds only `id`, `title` and `caption`. Print rounded or
formatted numbers, so the output is the same on every Python.
`python scripts/check_pylab.py` runs every lab and compares its output.

### 4.11 Charts: `chart`

```chart
id: supp-fit-l1-ch1
kind: line                 # bar | hbar | line | scatter | histogram
x: ["1", "2", "3", "4"]
series:
  - { name: "data", values: [1.2, 1.9, 3.1, 3.9] }
  - { name: "fit", values: [1.0, 2.0, 3.0, 4.0] }
y: { min: 0, max: 5, unit: "" }
alt: "Data points and the fitted line"
caption: "…"
```

1–4 series. In English write `x`, series `name`, `alt`, `caption`.

### 4.12 Concept map

```conceptmap
nodes:
  - { id: minor, label: "Minor" }
  - { id: cofactor, label: "Cofactor" }
  - { id: det, label: "Determinant" }
edges:
  - [minor, cofactor]
  - [cofactor, det]
```

Edges go from the idea you need first to the idea built on it; a third item
names the relation (`[a, b, "gives"]`). The site lays nodes out in layers from
left to right; the reader clicks a node to see what it needs and what it leads to.

### 4.13 Choosing the right visual, interactive widget, or 3D scene

Pick the tool that **teaches the concept**, never a decorative box:

| Teaching goal | Preferred LMD block |
|---|---|
| Exploring a function, tangent, shaded area, or parameter sensitivity | `widget plot` (use `params`, `points`, `shade`, or `trace` — avoid bare static plots when interaction clarifies the idea) |
| Showing motion, iteration, waves, distributions, induction, or mechanisms | `widget scene` (animated SVG with `params` and `time` + `still` frame) |
| Linear combinations, 2×2 transforms, row reduction, matrix product, cofactors | `widget vectors`, `lines`, `matrix2d`, `rowops`, `matmul`, `cofactor` |
| 3D geometry: intersecting planes, tangent planes, separating hyperplanes in $\mathbb{R}^3$ | `widget planes3d` (interactive rotatable 3D scene; can bind to `:num` page variables) |
| Brain anatomy, sensory organs, visual pathway, 10–20 EEG, 3D explodable brain | `widget brainmap` (use `explode`, `flow`, `measure`, and `model3d: true` on `deep` view) |
| EEG spectrum/filtering/aliasing, spiking neuron, ERP trial averaging | `widget signal`, `widget lif`, `widget erp` |
| Graphs, trees, Venn/Hasse diagrams, feasible polygons, tense timelines, geometry | `diagram` (clean static vector figure) or `widget hotspot` (tap-to-identify quiz) |
| Histograms, error convergence, empirical vs theoretical comparisons | `chart` (`bar`, `hbar`, `line`, `scatter`, `histogram`) |
| Multi-step algebraic, calculus, or logical proof | `derive` (line-by-line interactive reveal) |
| How concepts in a lesson or chapter connect | `conceptmap` |
| Hands-on numerical/statistical/algorithmic experiment | `pylab` (standard-library Python, verified via `scripts/check_pylab.py`) |
| Grammar contrast, vocabulary register, or purely lexical rules | Markdown table + retrieval quizzes (never force a decorative graph) |

---

## 5. Glossary

`courses/<course>/glossary.lmd` is a bundle with one glossary block:

```text
@@@ bundle
version: 2
course: elementary-linear-algebra
@@@
@@@ glossary
terms:
  - slug: basis
    fa: پایه
    en: Basis
    def_fa: 'مجموعه‌ای مستقل خطی که فضا را پدید می‌آورد.'
    def_en: 'A linearly independent set that spans the space.'
@@@
```

- `slug` follows the slug rules and is unique; `fa` and `en` are the term names;
  `def_fa` / `def_en` are one or two short sentences (inline math allowed).
- Use single quotes around definitions so backslashes stay single
  (`'$\det A$'`). Inside single quotes write an apostrophe as `''`.
- Keep the list in alphabetical order of `slug`. Link to terms from lessons with
  `:term[…]{id=slug}`.

---

## 6. Lesson template (pedagogy)

Each `##` is one step and does one job. Persian headings shown; English uses the
same structure.

```text
## (hook)              a short question or puzzle, best with a :::stage scene
## شهود / Intuition     :::intuition — a mental picture or analogy, plus a :::stage
## تعریف / Definition   :::definition[…] or :::theorem[…]; ::::depth for levels
## مثال / Example       ::::example[…] with :::solution (numbered steps); a derive fence helps
## دام / Pitfall        :::pitfall — one common mistake and why it is wrong
## بررسی / Check        two short quizzes of two different types
## تمرین / Practice     ::::exercise[…]: one quiz, 2–3 :::hint, :::solution
## جمع‌بندی / Summary    :::summary with 3–5 points, and a cards fence (≥ 3 cards)
```

The importer warns (it does not fail) when a normal lesson lacks any of:
a `:::stage` with a widget; ≥ 3 quizzes of ≥ 2 types; a `:::solution` with a
numbered list in each example; a `:::hint` in each exercise; a `:::pitfall`;
a `:::summary`; ≥ 3 cards; `alt` or `caption` on every widget; a `:::predict`.
It also warns about more than 3 plain paragraphs in a row: break text up with a
box, display math or a fence.

Good examples to copy the style from:
`courses/elementary-linear-algebra/chapters/03-ch3.lmd` (determinants) and
`chapters/04-ch4.lmd` (vector spaces).

---

### Lessons for self-study, classes and mentoring

A reader should be able to open the lesson directly, identify what they will
learn and check their own work. Write a standalone title, a short summary,
observable objectives and a source reference. Put existing prerequisite lesson
slugs in `requires`. Describe any other required knowledge or tools in the body.

- A conceptual lesson (`kind: lesson` or omitted) follows the template above.
- A project tutorial (`kind: lab`) includes the task, a reproducible input and
  procedure, expected output, an independent exercise and a worked solution or
  grading criteria. When a tool or widget is involved, include exact expected
  values or a static example that can be used without it.
- A review or exam (`review` or `exam`) states the scope and shows how readers
  can check their answers. Preserve the order and scoring between languages.

Keep published slugs stable when you revise a lesson so a syllabus or mentoring
assignment still points to the same page. Before distributing a link, open the
published page in each available language and check the title, prerequisites,
exercise and answer. Use the lesson page's citation when adding it to a syllabus.

### برای تألیف و معرفی درس به دانشجو

عنوان و خلاصه باید برای ورود مستقیم به درس قابل فهم باشند. هدفی بنویس که
بتوان در تمرین سنجید. درس‌های پیش‌نیاز را در `requires` و دانش یا ابزار
لازم را در متن بیاور. در آموزش عملی، ورودی، مراحل، خروجی مورد انتظار،
تمرین مستقل و معیار بررسی پاسخ را مشخص کن. پس از انتشار، پیوند هر زبان
را باز کن و متن، تمرین و پاسخ را بررسی کن. برای معرفی در سرفصل از بخش
«ارجاع به این درس» استفاده کن.

## 7. Content, humanization, and style rules

- **Write in your own words.** Never copy text, examples or exercises from a
  textbook, lecture slides or another site. Use fresh numbers in examples and
  exercises; cite the section in `source_ref` (e.g. `"§3.2"`).
- **Check every number.** Recompute every answer, determinant, inverse, limit,
  statistic, and eigenvalue. A wrong `answer` field marks correct readers wrong.
- **Write like an attentive human teacher — never telegraphic, never robotic.**
  - Give each idea enough room to breathe. Avoid cramming 5–7 definitions into
    one dense `:::definition` paragraph; split concepts, pair them with a small
    concrete example, and move formal proofs or advanced extensions into
    `::::depth` (`:::level[شهود / Intuitive]`, `:::level[دقیق / Rigorous]`,
    `:::level[کاربرد / Application]`).
  - Write **complete, clear questions** in quizzes and cards — never clipped
    stubs such as `"سود در (1,4)؟"` or `"دامنه 1/(x+4)؟"`.
  - In every worked `::::example` → `:::solution` and `derive` step, explain
    *why* the step is taken, not only the bare arithmetic line.
  - Design MCQ distractors around real misconceptions so `explain` actually
    teaches.
- **No verbatim copy-paste across distinct pedagogical roles:**
  - `prose` ≠ `caption` ≠ `alt`: `alt` describes what is visually drawn for a
    screen reader; `caption` invites exploration or states the takeaway; body
    prose interprets the meaning.
  - `:::reveal` ≠ quiz `explain`: `explain` gives crisp feedback on the choice;
    `:::reveal` bridges the learner into the lesson's core idea.
  - `:::summary` ≠ `cards`: `:::summary` synthesizes 3–5 conceptual takeaways as
    statements; `cards` test active recall (`why`, `cloze`, `apply`).
- **Persian style & register:**
  - Use a consistent, warm, direct academic **«تو»** register across all courses
    (`حساب کن`، `ببین`، `فرض کن`، `بنویس`). Never mix «تو» and «شما» inside a
    lesson or course.
  - Use standard half-spaces (ZWNJ: `می‌شود`، `نمی‌تواند`، `ماتریس‌ها`،
    `به‌دست`).
  - Wrap inline English words in Persian prose with `:en[…]`.
  - Link glossary concepts on first mention with `:term[…]{id=slug}`.
- **English style (humanized, natural prose):**
  - Write natural, idiomatic English for a thoughtful learner — never a literal
    word-for-word translation of the Persian (or the reverse).
  - Avoid generic LLM boilerplate and inflated filler: no *"plays a crucial role
    in"*, *"underscores the importance of"*, *"not just X, but Y"* (when nobody
    claimed X), *"delve"*, *"tapestry"*, *"crystal clear"*, or consecutive
    sentences opening with *Furthermore / Additionally / Moreover*. State the
    mechanism, number, or example directly.
- **Consistent KaTeX math (no mixed Unicode math):**
  - Put all variables, powers, roots, inequalities, set/logic operators, and
    expressions inside `$…$` or `$$…$$` (e.g., `$\sqrt{x-2}$`, `$x^2$`,
    `$x \ge 2$`, `$p \land q$`), not bare Unicode `√(x−2)`, `x²`, `≥`, `∧`.
  - Never place Persian characters inside `$…$` or `$$…$$`.
- No raw HTML, no external images, no single `#` headings, no links to private
  material.

---

## 8. Checking your work

```bash
pip install pyyaml
python scripts/lmdkit.py check                         # syntax & bilingual parity (every course)
python scripts/check_curriculum.py                     # catalog & learning-path consistency
python scripts/check_pylab.py                          # run every pylab block & match output
python scripts/quality_audit.py courses/<course> --strict --verbose   # editorial & humanization gate
python -m unittest discover -s scripts -p 'test_*.py'  # all regression & numerical tests
python scripts/lmdkit.py outline elementary-linear-algebra
python scripts/lmdkit.py build elementary-linear-algebra
```

`lmdkit.py check` finds structure errors, slug problems, unknown `requires`,
duplicate ids, and fa/en mismatches (step counts and fence sequences).
`quality_audit.py` catches editorial defects that pass syntax lint (duplicate
`caption`/`alt`/`prose`, `summary`/`cards`, `reveal`/`explain`, telegraphic
quizzes, bare Unicode math, missing `:term` links, register drift, ZWNJ errors,
and AI-prose clichés). The site's importer is stricter (it also validates every
quiz, widget and box); the `sync to site` workflow runs that full check as a
dry run on pull requests (§9). CI runs checks on every pull request.

---

## 9. How content reaches the site (for the site owner)

This repository is the only place lesson text is written. The site's database
holds what is published, and the admin panel stays the place to review and
publish. The `sync to site` workflow connects the two:

- **Pull request** (from a branch of this repository): a dry run. The site runs
  its full check (every quiz, widget and box) and the job summary lists what
  would change. Nothing is written.
- **Merge to `main`**: each course bundle is sent to the site.
  - A **new** lesson or chapter arrives as a **draft**. Review it and press
    *Publish both languages* in the admin.
  - A lesson that is **already live** takes the new text and is published again.
  - A lesson removed from this repository is **not** deleted on the site; the
    summary lists it so it can be unpublished in the admin.
- **Run workflow** (Actions tab): a dry run by default; untick it to sync now.

The site rebuilds when a sync republishes a lesson or changes a chapter (this
needs the site's build token; without it, run *Deploy production* in the site
repository). Don't edit lesson text in the admin: the next sync overwrites it.

Setup (once): the repository secret `LEARNING_SYNC_TOKEN` must equal the site's
`LEARNING_SYNC_TOKEN`. The optional variable `LEARNING_SYNC_URL` points at
another site (default `https://tahamohamadi.ir/api/learning/bundle-sync`).

By hand, on the server, the same import is still available:

```bash
python manage.py lmd_bundle_import --course <slug> - < chapter.lmd \
    [--accept-warnings] [--update-published] [--publish]
```

## 10. Curriculum, planning and quality evidence

Before a new course, consult [Master Curriculum](curriculum/MASTER_CURRICULUM.md), the [catalog](curriculum/course-catalog.json), and [quality gates](standards/QUALITY-GATES.md). Draft chapter plans under `curriculum/planned-courses/`; only create a directory under `courses/` with substantive LMD content and update the registry in the same PR. Never put empty bundles in the sync path. Preserve existing slugs and course-local `requires`; cross-course prerequisites are catalog metadata until the CMS explicitly supports them. Run `python scripts/check_curriculum.py` and `python -m unittest discover -s scripts -p 'test_*.py'` in addition to the existing checker. Record source checks, numerical verification, limitations, and accessibility review; CI is not scientific peer review.

Draft LMD may be checked outside courses/ using an explicit path, such as `python scripts/lmdkit.py check curriculum/drafts/<course-slug>`. It must not be synced before course registration and full CMS review.
