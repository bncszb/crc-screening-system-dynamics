"""Draw models/model.mdl in the layout of docs/model.drawio, as docs/model-from-mdl.svg.

Usage: uv run mdl-figure [--check]

Prints every mismatch with the diagram. With --check it only prints them
(no figure) and exits with status 1 if there are any.

Deterministic: the structure, values and polarities come only from the model;
the diagram supplies node positions and the expected links for comparison.

- Nodes: diagram elements matched to model variables by name, labelled with the
  model's type and initial value or equation. Model stocks missing from the
  diagram are added below it.
- Links: a link S -> T exists when T's equation (a stock's net flow) depends on
  S, directly or through variables not drawn in the diagram.
- Polarity: the sign of the change in T (a stock's net flow) when S is
  perturbed, evaluated at several points of the baseline run: + or -, 0 if no
  effect, ± if the sign changes.
- Mismatches with the diagram are red: links only in the model, polarities
  that differ, and dashed links or nodes the diagram has but the model lacks.
"""

import math
import re
import shutil
import sys
import tempfile
import warnings
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from html import escape, unescape
from pathlib import Path

import pysd

from crc_screening.config import (
    DRAWIO,
    FIGURE_FILL,
    FIGURE_INK,
    FIGURE_MISMATCH,
    FIGURE_SVG,
    MATERIAL_STROKE,
    MDL,
    POLARITY_SAMPLES,
    ROOT,
)


@dataclass
class Box:
    x: float
    y: float
    w: float
    h: float

    @property
    def center(self) -> tuple[float, float]:
        return self.x + self.w / 2, self.y + self.h / 2

    def border(self, dx: float, dy: float) -> tuple[float, float]:
        """Point where a ray from the center in direction (dx, dy) leaves the box."""
        cx, cy = self.center
        scale = min(
            (self.w / 2) / abs(dx) if dx else math.inf,
            (self.h / 2) / abs(dy) if dy else math.inf,
        )
        return cx + dx * scale, cy + dy * scale


def normalize(name: str) -> str:
    """Compare names ignoring case, spacing and Vensim's quotes ("FIT-pozitivitási arány")."""
    return " ".join(name.strip().strip('"').lower().split())


def label_lines(value: str) -> list[str]:
    text = re.sub(r"<\s*/?\s*(br|div|p)\b[^>]*>", "\n", value, flags=re.IGNORECASE)
    text = unescape(re.sub(r"<[^>]+>", "", text)).replace("\xa0", " ")
    return [line.strip() for line in text.splitlines() if line.strip()]


def read_diagram(
    path: Path = DRAWIO,
) -> tuple[dict[str, Box], set[tuple[str, str]], dict[tuple[str, str], str], set[tuple[str, str]]]:
    """Return connected nodes by name, edges, edge polarities, and material-flow edges (thick arrows)."""
    root = ET.parse(path).getroot().find("diagram/mxGraphModel/root")
    if root is None:
        raise SystemExit(f"{path.name} must be saved uncompressed.")
    cells = list(root.iter("mxCell"))
    edges = [c for c in cells if c.get("edge") == "1"]
    connected = {c.get(end) for c in edges for end in ("source", "target")}
    names, boxes = {}, {}
    for cell in cells:
        lines = label_lines(cell.get("value", ""))
        geometry = cell.find("mxGeometry")
        if cell.get("id") in connected and lines and geometry is not None:
            names[cell.get("id")] = lines[0]
            boxes[lines[0]] = Box(*(float(geometry.get(k, 0)) for k in ("x", "y", "width", "height")))
    links, signs, material = set(), {}, set()
    for edge in edges:
        pair = (names.get(edge.get("source")), names.get(edge.get("target")))
        if None in pair:
            continue
        links.add(pair)
        if float(parse_style(edge.get("style", "")).get("strokeWidth", 1)) >= MATERIAL_STROKE:
            material.add(pair)
        texts = label_lines(edge.get("value", "")) + [
            line
            for c in cells
            if c.get("parent") == edge.get("id")
            for line in label_lines(c.get("value", ""))
        ]
        signs_found = (t.replace("−", "-").replace("–", "-") for t in texts)  # minus sign, en dash
        sign = next((t for t in signs_found if t in {"+", "-", "?"}), None)
        if sign:
            signs[pair] = sign
    return boxes, links, signs, material


def parse_style(style: str) -> dict[str, str]:
    return dict(item.partition("=")[::2] for item in style.split(";") if item)


def align_material(
    links: set, signs: dict, material: set, model_links: dict
) -> tuple[set[tuple[str, str]], dict[tuple[str, str], str]]:
    """Express diagram material flows the way the model links them.

    An inflow is drawn flow -> stock and expected to be +. An outflow is drawn
    stock -> flow, but in the model the flow drains the stock: flow -> stock, -.
    """
    links, signs = set(links), dict(signs)
    for source, target in material:
        if (source, target) not in model_links and (target, source) in model_links:
            links.discard((source, target))
            signs.pop((source, target), None)
            links.add((target, source))
            signs.setdefault((target, source), "-")
        else:
            signs.setdefault((source, target), "+")
    return links, signs


def read_equations(path: Path = MDL) -> dict[str, str]:
    text = path.read_text().removeprefix("{UTF-8}")
    equations = {}
    for entry in text.split("|"):
        definition = entry.split("~")[0].strip()
        if "=" in definition:
            name, _, expression = definition.partition("=")
            equations[normalize(name)] = " ".join(expression.split())
    return equations


class Model:
    def __init__(self, directory: Path, mdl: Path = MDL) -> None:
        self.mdl = mdl
        source = directory / mdl.name
        shutil.copyfile(mdl, source)
        self.model = pysd.read_vensim(source)
        doc = self.model.doc.set_index("Py Name")
        self.real = {str(py): str(row["Real Name"]) for py, row in doc.iterrows()}
        self.kind = {
            str(py): {"Stateful": "Stock", "Constant": "Constant"}.get(row["Type"], "Auxiliary")
            for py, row in doc.iterrows()
        }
        self.stocks = sorted(py for py in self.real if f"_integ_{py}" in self.model.dependencies)
        self.dt = float(self.model.components.time_step())
        final = float(self.model.components.final_time()) - self.dt
        start = float(self.model.components.initial_time())
        steps = round((final - start) / self.dt)
        self.times = sorted(
            {start + self.dt * round(steps * i / (POLARITY_SAMPLES - 1)) for i in range(POLARITY_SAMPLES)}
        )
        self.model.reload()
        self.baseline = self.model.run(
            return_timestamps=self.times, return_columns=[self.real[p] for p in self.real if p != "time"]
        )

    def inputs(self, py: str) -> set[str]:
        deps = self.model.dependencies
        if f"_integ_{py}" in deps:
            return set(deps[f"_integ_{py}"]["step"])
        return set(deps.get(py, {}))

    def links(self, shown: set[str]) -> set[tuple[str, str]]:
        """Links between shown variables, tracing through variables not shown."""
        found = set()
        for target in shown:
            seen, queue = set(), sorted(self.inputs(target))
            while queue:
                source = queue.pop()
                if source in seen or source == target or source.startswith("_"):
                    continue
                seen.add(source)
                if source in shown:
                    found.add((source, target))
                else:
                    queue += sorted(self.inputs(source))
        return found

    def response(self, target: str, t: float, stocks: dict, params: dict) -> float:
        self.model.reload()
        name = self.real[target]
        run = self.model.run(
            initial_condition=(t, stocks), params=params, return_timestamps=[t, t + self.dt], return_columns=[name]
        )[name]
        if target in self.stocks:
            return (run.iloc[1] - run.iloc[0]) / self.dt
        return run.iloc[0]

    def polarity(self, source: str, target: str) -> str:
        signs = set()
        for t in self.times:
            stocks = {self.real[s]: float(self.baseline.loc[t, self.real[s]]) for s in self.stocks}
            value = float(self.baseline.loc[t, self.real[source]])
            step = 1e-4 * max(1.0, abs(value))
            nudged_stocks, params = dict(stocks), {}
            if source in self.stocks:
                nudged_stocks[self.real[source]] = value + step
            else:
                params[self.real[source]] = value + step
            delta = self.response(target, t, nudged_stocks, params) - self.response(target, t, stocks, {})
            signs.add("0" if abs(delta) < 1e-9 * step else "+" if delta > 0 else "-")
        signs.discard("0") if len(signs) > 1 else None
        return "±" if signs == {"+", "-"} else signs.pop()


def text(x: float, y: float, content: str, **attrs: str) -> str:
    extra = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle"{extra}>{escape(content)}</text>'


@dataclass
class Comparison:
    """The model's structure set against the diagram, by diagram name."""

    boxes: dict[str, Box]
    shown: dict[str, str]  # model py name -> name in the figure
    added: list[str]  # model stocks the diagram lacks (py names)
    missing_nodes: list[str]  # diagram elements the model lacks
    model_links: dict[tuple[str, str], str]  # model link -> polarity
    links: set[tuple[str, str]]  # diagram links
    signs: dict[tuple[str, str], str]  # diagram polarities

    def mismatches(self) -> list[str]:
        found = [f"Element only in the diagram: {name}" for name in self.missing_nodes]
        found += [f"Stock only in the model: {self.shown[py]}" for py in self.added]
        for source, target in sorted(set(self.model_links) | self.links):
            link = f"{source} -> {target}"
            sign, expected = self.model_links.get((source, target)), self.signs.get((source, target))
            if sign is None:
                found.append(f"Link only in the diagram: {link} ({expected or '?'})")
            elif (source, target) not in self.links:
                found.append(f"Link only in the model: {link} ({sign})")
            elif expected and expected != sign:
                found.append(f"Polarity differs: {link} is {sign} in the model, {expected} in the diagram")
        return found


def compare(model: Model, boxes: dict[str, Box], links: set, signs: dict, material: set | None = None) -> Comparison:
    boxes = dict(boxes)
    by_name = {normalize(model.real[py]): py for py in model.real}
    shown = {by_name[normalize(n)]: n for n in boxes if normalize(n) in by_name}
    missing_nodes = [n for n in boxes if normalize(n) not in by_name]

    bottom = max((b.y + b.h for b in boxes.values()), default=0)
    left = min((b.x for b in boxes.values()), default=0)
    added = [s for s in model.stocks if s not in shown]
    for i, py in enumerate(added):
        name = model.real[py]
        boxes[name] = Box(left + i * 150, bottom + 60, 120, 60)
        shown[py] = name

    model_links = {(shown[s], shown[t]): model.polarity(s, t) for s, t in sorted(model.links(set(shown)))}
    links, signs = align_material(links, signs, material or set(), model_links)
    return Comparison(boxes, shown, added, missing_nodes, model_links, links, signs)


def render(model: Model, boxes: dict[str, Box], links: set, signs: dict, material: set | None = None) -> str:
    return draw(model, compare(model, boxes, links, signs, material))


def draw(model: Model, comparison: Comparison) -> str:
    equations = read_equations(model.mdl)
    boxes, shown, added = comparison.boxes, comparison.shown, comparison.added
    missing_nodes, model_links = comparison.missing_nodes, comparison.model_links
    links, signs = comparison.links, comparison.signs
    all_links = sorted(set(model_links) | links)
    pairs = set(all_links)

    out = []
    for source, target in all_links:
        a, b = boxes[source], boxes[target]
        (ax, ay), (bx, by) = a.center, b.center
        dx, dy = bx - ax, by - ay
        length = math.hypot(dx, dy) or 1
        nx, ny = -dy / length, dx / length
        bend = 30 if (target, source) in pairs else 0
        mx, my = (ax + bx) / 2 + nx * bend, (ay + by) / 2 + ny * bend
        sx, sy = a.border(mx - ax, my - ay)
        tx, ty = b.border(mx - bx, my - by)
        in_model, in_diagram = (source, target) in model_links, (source, target) in links
        sign = model_links.get((source, target), "")
        expected = signs.get((source, target))
        if not in_model:
            colour, dash, label = FIGURE_MISMATCH, ' stroke-dasharray="6 4"', f"missing ({expected or '?'})"
        elif not in_diagram:
            colour, dash, label = FIGURE_MISMATCH, "", f"{sign} (not in diagram)"
        elif expected and expected != sign:
            colour, dash, label = FIGURE_MISMATCH, "", f"{sign} (diagram {expected})"
        else:
            colour, dash, label = FIGURE_INK, "", sign
        marker = "arrow-red" if colour == FIGURE_MISMATCH else "arrow"
        out.append(
            f'<path d="M{sx:.1f},{sy:.1f} Q{2 * mx - (sx + tx) / 2:.1f},{2 * my - (sy + ty) / 2:.1f} '
            f'{tx:.1f},{ty:.1f}" fill="none" stroke="{colour}" stroke-width="1.5"{dash} marker-end="url(#{marker})"/>'
        )
        out.append(text(mx + nx * 14, my + ny * 14 + 5, label, fill=colour, font_size="14", font_weight="bold"))

    for py, name in sorted(shown.items(), key=lambda item: item[1]):
        box, kind = boxes[name], model.kind[py]
        stroke = FIGURE_MISMATCH if py in added else FIGURE_INK
        if kind == "Stock":
            detail = f"initial {model.baseline.iloc[0][model.real[py]]:g}"
        else:
            detail = f"= {equations.get(normalize(name), '?')}"
        detail = detail if len(detail) <= 24 else detail[:23] + "…"
        cx, cy = box.center
        out.append(
            f'<rect x="{box.x}" y="{box.y}" width="{box.w}" height="{box.h}" rx="10" '
            f'fill="{FIGURE_FILL[kind]}" stroke="{stroke}" stroke-width="1.5"/>'
        )
        out.append(text(cx, cy - 10, name, font_weight="bold"))
        out.append(text(cx, cy + 6, kind + (" (not in diagram)" if py in added else ""), font_size="11"))
        out.append(text(cx, cy + 20, detail, font_size="11"))
    for name in missing_nodes:
        box = boxes[name]
        cx, cy = box.center
        out.append(
            f'<rect x="{box.x}" y="{box.y}" width="{box.w}" height="{box.h}" rx="10" '
            f'fill="white" stroke="{FIGURE_MISMATCH}" stroke-width="1.5" stroke-dasharray="6 4"/>'
        )
        out.append(text(cx, cy - 4, name, font_weight="bold", fill=FIGURE_MISMATCH))
        out.append(text(cx, cy + 12, "missing in model", font_size="11", fill=FIGURE_MISMATCH))

    xs = [v for b in boxes.values() for v in (b.x, b.x + b.w)]
    ys = [v for b in boxes.values() for v in (b.y, b.y + b.h)]
    pad = 50
    x0, y0, width, height = min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
    marker = (
        '<marker id="{id}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{fill}"/></marker>'
    )
    header = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:g} {y0:g} {width:g} {height:g}" '
        f'width="{width:g}" height="{height:g}" font-family="Helvetica, Arial, sans-serif" font-size="13">'
    )
    return "\n".join(
        [
            header,
            f'<rect x="{x0:g}" y="{y0:g}" width="{width:g}" height="{height:g}" fill="white"/>',
            "<defs>",
            marker.format(id="arrow", fill=FIGURE_INK),
            marker.format(id="arrow-red", fill=FIGURE_MISMATCH),
            "</defs>",
            *out,
            "</svg>",
            "",
        ]
    )


def main() -> None:
    """Write the figure and list the mismatches; with --check, only list them and fail if any."""
    warnings.filterwarnings("ignore", module="pysd")
    boxes, links, signs, material = read_diagram()
    with tempfile.TemporaryDirectory() as directory:
        model = Model(Path(directory))
        comparison = compare(model, boxes, links, signs, material)
        if "--check" not in sys.argv:
            FIGURE_SVG.write_text(draw(model, comparison))
            print(f"Wrote {FIGURE_SVG.relative_to(ROOT)}.")
    mismatches = comparison.mismatches()
    for line in mismatches:
        print(f"- {line}")
    if not mismatches:
        print("The model matches the diagram.")
    elif "--check" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
