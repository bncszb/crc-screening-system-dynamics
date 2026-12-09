from pathlib import Path

import pytest

from crc_screening.mdl_figure import (
    Box,
    Model,
    align_material,
    compare,
    label_lines,
    normalize,
    read_diagram,
    read_equations,
    render,
)

# S is a stock filled by X; X falls as S rises; Y = k * S with k = 0.
MDL = """{UTF-8}
S = INTEG(Inflow, 1)
    ~ dmnl
    ~
    |
Inflow = Rate * X
    ~ 1/Year
    ~
    |
Rate = 0.5
    ~ 1/Year
    ~
    |
X = 2 - S
    ~ dmnl
    ~
    |
Y = k * S
    ~ dmnl
    ~
    |
k = 0
    ~ dmnl
    ~
    |
INITIAL TIME = 0
    ~ Year
    ~
    |
FINAL TIME = 4
    ~ Year
    ~
    |
TIME STEP = 0.25
    ~ Year
    ~
    |
SAVEPER = TIME STEP
    ~ Year
    ~
    |
"""


def drawio(*cells: str) -> str:
    body = "\n".join(cells)
    return (
        '<mxfile><diagram name="Page-1"><mxGraphModel><root>'
        f'<mxCell id="0"/><mxCell id="1" parent="0"/>{body}'
        "</root></mxGraphModel></diagram></mxfile>"
    )


def vertex(id: str, value: str, x: int, y: int) -> str:
    return (
        f'<mxCell id="{id}" value="{value}" vertex="1" parent="1">'
        f'<mxGeometry x="{x}" y="{y}" width="120" height="60" as="geometry"/></mxCell>'
    )


def edge(id: str, source: str, target: str, value: str = "", label: str | None = None) -> str:
    xml = f'<mxCell id="{id}" value="{value}" edge="1" parent="1" source="{source}" target="{target}"/>'
    if label is not None:
        xml += f'<mxCell id="{id}-label" value="{label}" style="edgeLabel;" vertex="1" parent="{id}"/>'
    return xml


@pytest.fixture
def mdl(tmp_path: Path) -> Path:
    path = tmp_path / "model.mdl"
    path.write_text(MDL)
    return path


@pytest.fixture
def model(mdl: Path, tmp_path: Path) -> Model:
    directory = tmp_path / "build"
    directory.mkdir()
    return Model(directory, mdl)


def test_normalize_ignores_case_and_spacing() -> None:
    assert normalize("  Adjustment   time A ") == "adjustment time a"
    assert normalize('"FIT-pozitivitási arány"') == "fit-pozitivitási arány"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("A<div>Stock<br>Initial 30</div>", ["A", "Stock", "Initial 30"]),
        ("<div>E</div>initial 20", ["E", "initial 20"]),
        ("<b>Bold</b>&amp;&nbsp;more", ["Bold& more"]),
        ("", []),
        ("plain", ["plain"]),
    ],
)
def test_label_lines_turns_html_into_text_lines(value: str, expected: list[str]) -> None:
    assert label_lines(value) == expected


def test_box_border_points() -> None:
    box = Box(0, 0, 100, 50)
    assert box.center == (50, 25)
    assert box.border(1, 0) == (100, 25)
    assert box.border(0, -1) == (50, 0)
    assert box.border(1, 1) == (75, 50)


def test_read_equations(mdl: Path) -> None:
    equations = read_equations(mdl)
    assert equations["s"] == "INTEG(Inflow, 1)"
    assert equations["x"] == "2 - S"
    assert equations["saveper"] == "TIME STEP"


def test_read_diagram_collects_connected_nodes_edges_and_signs(tmp_path: Path) -> None:
    path = tmp_path / "model.drawio"
    path.write_text(
        drawio(
            vertex("a", "A&lt;div&gt;Stock&lt;/div&gt;", 0, 0),
            vertex("b", "B", 200, 0),
            vertex("c", "C", 0, 200),
            vertex("note", "Free text note", 400, 400),
            edge("ab", "a", "b", label="+"),
            edge("bc", "b", "c", value="-"),
            edge("ca", "c", "a", value="−"),
            '<mxCell id="flow" edge="1" parent="1" source="a" target="c" style="strokeWidth=4;">'
            '<mxGeometry relative="1" as="geometry"/></mxCell>',
            '<mxCell id="dangling" edge="1" parent="1" source="a"/>',
        )
    )
    boxes, links, signs, material = read_diagram(path)
    assert set(boxes) == {"A", "B", "C"}
    assert boxes["B"] == Box(200, 0, 120, 60)
    assert links == {("A", "B"), ("B", "C"), ("C", "A"), ("A", "C")}
    assert signs == {("A", "B"): "+", ("B", "C"): "-", ("C", "A"): "-"}
    assert material == {("A", "C")}


def test_align_material_matches_inflows_and_outflows_to_the_model() -> None:
    material = {("Inflow", "Stock"), ("Stock", "Outflow")}
    model_links = {("Inflow", "Stock"): "+", ("Outflow", "Stock"): "-"}
    links, signs = align_material(set(material), {}, material, model_links)
    assert links == {("Inflow", "Stock"), ("Outflow", "Stock")}
    assert signs == {("Inflow", "Stock"): "+", ("Outflow", "Stock"): "-"}


def test_render_matches_a_drawn_outflow(model: Model) -> None:
    boxes = {"S": Box(0, 0, 120, 60), "X": Box(300, 0, 120, 60)}
    drawn = {("S", "X"), ("X", "S")}
    # S -> X drawn as a thick outflow arrow: the model's S -> X influence (-) exists,
    # so it stays an ordinary link and keeps its own sign.
    svg = render(model, boxes, drawn, {("X", "S"): "+", ("S", "X"): "-"}, {("S", "X")})
    assert "not in diagram" not in svg and "missing" not in svg


def test_read_diagram_rejects_compressed_files(tmp_path: Path) -> None:
    path = tmp_path / "model.drawio"
    path.write_text('<mxfile><diagram name="Page-1">7VhNb9swDP01</diagram></mxfile>')
    with pytest.raises(SystemExit, match="uncompressed"):
        read_diagram(path)


def test_model_classifies_variables(model: Model) -> None:
    assert model.stocks == ["s"]
    assert model.kind["s"] == "Stock"
    assert model.kind["rate"] == "Constant"
    assert model.kind["x"] == "Auxiliary"
    assert model.times == [0.0, 1.0, 2.0, 2.75, 3.75]


def test_links_trace_through_hidden_variables(model: Model) -> None:
    # Inflow and Rate are not shown, so X reaches S through Inflow.
    assert model.links({"s", "x", "y"}) == {("x", "s"), ("s", "x"), ("s", "y")}
    assert model.links({"s", "rate"}) == {("rate", "s")}


@pytest.mark.parametrize(
    ("source", "target", "sign"),
    [("x", "s", "+"), ("s", "x", "-"), ("rate", "s", "+"), ("s", "y", "0")],
)
def test_polarity(model: Model, source: str, target: str, sign: str) -> None:
    assert model.polarity(source, target) == sign


def test_render_marks_mismatches(model: Model) -> None:
    boxes = {"S": Box(0, 0, 120, 60), "X": Box(300, 0, 120, 60), "Q": Box(0, 200, 120, 60)}
    links = {("X", "S"), ("S", "X"), ("Q", "S")}
    signs = {("X", "S"): "-", ("S", "X"): "-", ("Q", "S"): "+"}
    svg = render(model, boxes, links, signs)
    assert svg.startswith("<svg") and svg.rstrip().endswith("</svg>")
    assert "+ (diagram -)" in svg  # X -> S has the wrong sign in the diagram
    assert ">-</text>" in svg  # S -> X matches
    assert "missing (+)" in svg  # Q -> S is only in the diagram
    assert "missing in model" in svg  # Q is not a model variable
    assert "initial 1" in svg
    assert "= 2 - S" in svg


def test_render_adds_stocks_missing_from_the_diagram(model: Model) -> None:
    svg = render(model, {"X": Box(0, 0, 120, 60)}, set(), {})
    assert "Stock (not in diagram)" in svg
    assert "- (not in diagram)" in svg  # S -> X exists only in the model


def test_mismatches_lists_every_disagreement(model: Model) -> None:
    boxes = {"S": Box(0, 0, 120, 60), "X": Box(300, 0, 120, 60), "Y": Box(0, 200, 120, 60), "Q": Box(300, 200, 120, 60)}
    links = {("X", "S"), ("Q", "S")}
    signs = {("X", "S"): "-", ("Q", "S"): "+"}
    assert compare(model, boxes, links, signs).mismatches() == [
        "Element only in the diagram: Q",
        "Link only in the diagram: Q -> S (+)",
        "Link only in the model: S -> X (-)",
        "Link only in the model: S -> Y (0)",
        "Polarity differs: X -> S is + in the model, - in the diagram",
    ]


def test_mismatches_reports_stocks_missing_from_the_diagram(model: Model) -> None:
    comparison = compare(model, {"X": Box(0, 0, 120, 60)}, set(), {})
    assert "Stock only in the model: S" in comparison.mismatches()


def test_matching_diagram_has_no_mismatches(model: Model) -> None:
    boxes = {"S": Box(0, 0, 120, 60), "X": Box(300, 0, 120, 60)}
    links = {("X", "S"), ("S", "X")}
    assert compare(model, boxes, links, {("X", "S"): "+", ("S", "X"): "-"}).mismatches() == []
