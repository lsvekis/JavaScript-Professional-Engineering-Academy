"""Builds projects 2–8, 10 and 11–60 from their specs (project 1 and 9 are hand-written).
Usage: python3 tools/build_projects.py [number ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from project_kit import build
from projects_l1 import PROJECTS as L1
from projects_l2a import P11, P12, P13, P14, P15
from projects_l2b import P16, P17, P18, P19, P20
from projects_l3a import P21, P22, P23, P24, P25
from projects_l3b import PROJECTS as L3B
import importlib
MORE = []
for mod in ("projects_l4a", "projects_l4b", "projects_l5a", "projects_l5b", "projects_l6a", "projects_l6b"):
    try: m = importlib.import_module(mod)
    except ModuleNotFoundError: continue
    MORE += [getattr(m, k) for k in sorted(dir(m)) if k.startswith("P") and k[1:].isdigit()]

ALL = L1 + [P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25] + L3B + MORE

if __name__ == "__main__":
    only = {int(a) for a in sys.argv[1:]}
    for spec in ALL:
        if not only or spec["number"] in only:
            print(build(spec), "written")
