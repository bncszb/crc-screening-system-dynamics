"""
Python model 'model.py'
Translated using PySD
"""

from pathlib import Path

from pysd.py_backend.statefuls import Integ
from pysd import Component

__pysd_version__ = "3.15.0"

__data = {"scope": None, "time": lambda: 0}

_root = Path(__file__).parent


component = Component()

#######################################################################
#                          CONTROL VARIABLES                          #
#######################################################################

_control_vars = {
    "initial_time": lambda: 0,
    "final_time": lambda: 20,
    "time_step": lambda: 0.125,
    "saveper": lambda: time_step(),
}


def _init_outer_references(data):
    for key in data:
        __data[key] = data[key]


@component.add(name="Time")
def time():
    """
    Current time of the model.
    """
    return __data["time"]()


@component.add(
    name="INITIAL TIME", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def initial_time():
    return __data["time"].initial_time()


@component.add(
    name="FINAL TIME", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def final_time():
    return __data["time"].final_time()


@component.add(
    name="TIME STEP", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def time_step():
    return __data["time"].time_step()


@component.add(
    name="SAVEPER",
    units="Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"time_step": 1},
)
def saveper():
    return __data["time"].saveper()


#######################################################################
#                           MODEL VARIABLES                           #
#######################################################################


@component.add(
    name="A",
    units="dmnl",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_a": 1},
    other_deps={"_integ_a": {"initial": {}, "step": {"a_change": 1}}},
)
def a():
    """
    Illustrative stock; increased by C. Initial value 30 taken from the diagram node label (user-confirmed; supersedes the note box value 0).
    """
    return _integ_a()


_integ_a = Integ(lambda: a_change(), lambda: 30, "_integ_a")


@component.add(
    name="A change",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"c": 1, "a": 1, "adjustment_time_a": 1},
)
def a_change():
    return (c() - a()) / adjustment_time_a()


@component.add(
    name="B",
    units="dmnl",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_b": 1},
    other_deps={"_integ_b": {"initial": {}, "step": {"b_change": 1}}},
)
def b():
    """
    Illustrative stock; increased by A.
    """
    return _integ_b()


_integ_b = Integ(lambda: b_change(), lambda: 0, "_integ_b")


@component.add(
    name="B change",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"a": 1, "b": 1, "adjustment_time_b": 1},
)
def b_change():
    return (a() - b()) / adjustment_time_b()


@component.add(
    name="C",
    units="dmnl",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_c": 1},
    other_deps={"_integ_c": {"initial": {}, "step": {"c_change": 1}}},
)
def c():
    """
    Illustrative stock; decreased by B and D.
    """
    return _integ_c()


_integ_c = Integ(lambda: c_change(), lambda: 1, "_integ_c")


@component.add(
    name="C change",
    units="1/Year",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"b": 1, "d": 1, "c": 1, "adjustment_time_c": 1},
)
def c_change():
    """
    Assumption: D combines with B additively in the denominator, so it lowers C's target like B does (negative polarity).
    """
    return (1 / (1 + b() + d()) - c()) / adjustment_time_c()


@component.add(
    name="D",
    units="dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"k": 1, "e": 1},
)
def d():
    """
    Illustrative auxiliary; increased by E, decreases C. Assumption: D is proportional to E with multiplier k (user-chosen).
    """
    return k() * e()


@component.add(
    name="E",
    units="dmnl",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_e": 1},
    other_deps={"_integ_e": {"initial": {}, "step": {}}},
)
def e():
    """
    Illustrative stock; increases D. Initial value 20 from the diagram node label. Assumption: E has no inflows or outflows (none drawn), so it stays at 20; unit dmnl like the other stocks.
    """
    return _integ_e()


_integ_e = Integ(lambda: 0, lambda: 20, "_integ_e")


@component.add(name="k", units="dmnl", comp_type="Constant", comp_subtype="Normal")
def k():
    """
    Sensitivity of D to E. Assumption: k = 0 (user-chosen), so D = 0 and results match the model before E was added.
    """
    return 0


@component.add(
    name="Adjustment time A", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def adjustment_time_a():
    return 1


@component.add(
    name="Adjustment time B", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def adjustment_time_b():
    return 1


@component.add(
    name="Adjustment time C", units="Year", comp_type="Constant", comp_subtype="Normal"
)
def adjustment_time_c():
    return 1
