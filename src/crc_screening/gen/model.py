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
    "final_time": lambda: 10,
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
    name="INITIAL TIME", units="év", comp_type="Constant", comp_subtype="Normal"
)
def initial_time():
    return __data["time"].initial_time()


@component.add(
    name="FINAL TIME", units="év", comp_type="Constant", comp_subtype="Normal"
)
def final_time():
    return __data["time"].final_time()


@component.add(
    name="TIME STEP", units="év", comp_type="Constant", comp_subtype="Normal"
)
def time_step():
    return __data["time"].time_step()


@component.add(
    name="SAVEPER",
    units="év",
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
    name="Szűrt lakosság",
    units="fő",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_szurt_lakossag": 1},
    other_deps={"_integ_szurt_lakossag": {"initial": {}, "step": {"szures": 1}}},
)
def szurt_lakossag():
    """
    Készlet. Minden elvégzett tesztet beszámít, ezért meghaladhatja a célpopulációt.
    """
    return _integ_szurt_lakossag()


_integ_szurt_lakossag = Integ(lambda: szures(), lambda: 0, "_integ_szurt_lakossag")


@component.add(
    name="Kolonoszkópos várólista",
    units="fő",
    comp_type="Stateful",
    comp_subtype="Integ",
    depends_on={"_integ_kolonoszkopos_varolista": 1},
    other_deps={
        "_integ_kolonoszkopos_varolista": {
            "initial": {},
            "step": {"pozitiv_fitbeutalok": 1, "kolonoszkopiak": 1},
        }
    },
)
def kolonoszkopos_varolista():
    """
    Készlet.
    """
    return _integ_kolonoszkopos_varolista()


_integ_kolonoszkopos_varolista = Integ(
    lambda: pozitiv_fitbeutalok() - kolonoszkopiak(),
    lambda: 5000,
    "_integ_kolonoszkopos_varolista",
)


@component.add(
    name="Szűrés",
    units="fő/év",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"celpopulacio": 1, "reszveteli_arany": 1},
)
def szures():
    """
    Áramlás a Szűrt lakosság készletbe.
    """
    return celpopulacio() * reszveteli_arany()


@component.add(
    name='"Pozitív FIT-beutalók"',
    units="fő/év",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"szures": 1, "fitpozitivitasi_arany": 1},
)
def pozitiv_fitbeutalok():
    """
    Áramlás a Kolonoszkópos várólista készletbe.
    """
    return szures() * fitpozitivitasi_arany()


@component.add(
    name="Kolonoszkópiák",
    units="fő/év",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"kolonoszkopos_kapacitas": 1},
)
def kolonoszkopiak():
    """
    Áramlás a Kolonoszkópos várólista készletből.
    """
    return kolonoszkopos_kapacitas()


@component.add(
    name="Társas norma",
    units="dmnl",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"normaerosseg": 1, "szurt_lakossag": 1, "celpopulacio": 1},
)
def tarsas_norma():
    """
    Segédváltozó (R1 hurok).
    """
    return normaerosseg() * szurt_lakossag() / celpopulacio()


@component.add(
    name="Részvételi arány",
    units="1/év",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={
        "alap_reszveteli_arany": 1,
        "tarsas_norma": 1,
        "varakozasi_ido": 1,
        "varakozasi_erzekenyseg": 1,
    },
)
def reszveteli_arany():
    """
    Segédváltozó (R1 és B1 hurok).
    """
    return (
        alap_reszveteli_arany()
        * (1 + tarsas_norma())
        / (1 + varakozasi_erzekenyseg() * varakozasi_ido())
    )


@component.add(
    name="Várakozási idő",
    units="év",
    comp_type="Auxiliary",
    comp_subtype="Normal",
    depends_on={"kolonoszkopos_varolista": 1, "kolonoszkopos_kapacitas": 1},
)
def varakozasi_ido():
    """
    Segédváltozó (B1 hurok).
    """
    return kolonoszkopos_varolista() / kolonoszkopos_kapacitas()


@component.add(
    name="Célpopuláció", units="fő", comp_type="Constant", comp_subtype="Normal"
)
def celpopulacio():
    """
    Paraméter.
    """
    return 2700000


@component.add(
    name="Alap részvételi arány",
    units="1/év",
    comp_type="Constant",
    comp_subtype="Normal",
)
def alap_reszveteli_arany():
    """
    Paraméter.
    """
    return 0.15


@component.add(
    name="Normaerősség", units="dmnl", comp_type="Constant", comp_subtype="Normal"
)
def normaerosseg():
    """
    Paraméter.
    """
    return 0.5


@component.add(
    name="Várakozási érzékenység",
    units="1/év",
    comp_type="Constant",
    comp_subtype="Normal",
)
def varakozasi_erzekenyseg():
    """
    Paraméter.
    """
    return 1


@component.add(
    name='"FIT-pozitivitási arány"',
    units="dmnl",
    comp_type="Constant",
    comp_subtype="Normal",
)
def fitpozitivitasi_arany():
    """
    Paraméter.
    """
    return 0.07


@component.add(
    name="Kolonoszkópos kapacitás",
    units="fő/év",
    comp_type="Constant",
    comp_subtype="Normal",
)
def kolonoszkopos_kapacitas():
    """
    Paraméter.
    """
    return 20000
