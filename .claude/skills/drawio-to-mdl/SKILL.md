---
name: drawio-to-mdl
description: Translate the draw.io system dynamics diagram (docs/model.drawio) into the Vensim source (models/model.mdl). Use when the user asks to apply diagram changes to the model.
---

# draw.io → Vensim .mdl

Input: `docs/model.drawio`. Output: `models/model.mdl`. Nothing else is
changed or run. The drawing conventions are in `docs/rajzolasi-utmutato.md`
(Hungarian, short): read it first. It is a proposal, not a rule: interpret
diagrams that deviate from it, and ask when the meaning is unclear.

## 1. Read the diagram

Read `docs/model.drawio` and the current `models/model.mdl`. If the
`<diagram>` element holds base64 text instead of an `<mxGraphModel>`, the file
is compressed: stop and ask the user to save it uncompressed
(draw.io: File → Properties → uncheck Compressed).

In the XML, collect from every page:

- **Vertices** (`vertex="1"`): the label is in `value`, or in `label` on
  a wrapping `<UserObject>`/`<object>`, whose other attributes are custom
  properties (draw.io "Edit Data"). Labels are HTML-escaped HTML: treat
  `<br>`, `<div>` and `<p>` as line breaks and decode entities. Diagrams are
  informal, so a label like `A<div>Stock<br>Initial 30</div>` means element
  `A`, type stock, initial value 30.
- **Edges** (`edge="1"`): `source` and `target` are vertex ids. An edge's text
  is its own `value` plus the `value` of every vertex whose `parent` is the
  edge id (edge-label boxes, often `style="edgeLabel;..."`). `+`/`-`/`?` are
  polarities; other text may give a delay, strength, flow name or equation.
  A thick stroke or block arrow suggests a material flow, a thin one an
  influence. An edge missing `source` or `target` is not attached: report it.
- **Free text boxes**: vertices with no edges, or with a `text;` style. They often
  hold simulation settings, equations, units, initial values or notes on
  several elements. Match them to elements by name.
- **Style hints**: shape (`ellipse`, `rhombus`, `hexagon`, `rounded`),
  `fillColor`, `strokeWidth`, as defined in the drawing guide.

## 2. Build the model

Classify every element as stock, flow, auxiliary or parameter, using in order:
custom properties, label text, shape/colour from the drawing guide, then
structure.

For each piece of information, record whether it is:

- **Explicit**: written in the diagram. Keep it.
- **Derived**: follows unambiguously, such as stock = INTEG(inflows − outflows).
- **Missing**: needed to simulate but absent, such as an equation for a variable
  with several inputs, a unit, an initial value, or a parameter value.

Check the diagram against `models/model.mdl` and against itself. Report
conflicts, for example an initial value in a node label that differs from a
free-text note. Also report elements that are new, removed, or disconnected.
Every equation must agree with the incoming edges: each input referenced in
an equation has an edge, each edge into a calculated variable appears in its
equation, and the sign of the partial derivative matches the polarity.

## 3. Ask before assuming

Present the missing and conflicting items in one list, each with a suggested
value or equation and its effect, and wait for answers. Never invent
equations, values or combination rules silently (guide section 3: arrows do
not say how several inputs combine). If the user asks you to go ahead with your suggestions, record each
one in the `.mdl` comment field as `Assumption: ...`.

## 4. Write models/model.mdl

Vensim syntax: start with `{UTF-8}`; each variable is
`name = expression` then `~ unit`, `~ comment`, `|` on separate lines;
stocks use `INTEG(net flow, initial value)`; keep the control block
(`INITIAL TIME`, `FINAL TIME`, `TIME STEP`, `SAVEPER`). Keep existing
names, units and comments where the diagram does not change them.

## 5. Report

Summarise the elements and edges translated, the equations written (explicit,
derived or accepted assumption), conflicts and how they were resolved, and
the diff to `models/model.mdl`. Tell the user that `just translate` regenerates
the PySD model.
