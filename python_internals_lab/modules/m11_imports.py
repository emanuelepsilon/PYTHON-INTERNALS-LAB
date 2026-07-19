import importlib
import sys

from python_internals_lab.core import Experiment, Lab


def cache_experiment():
    before = id(importlib.import_module("json"))
    after = id(importlib.import_module("json"))
    return {
        "same module identity": before == after,
        "cached in sys.modules": "json" in sys.modules,
        "module name": sys.modules["json"].__name__,
        "package": sys.modules["json"].__package__,
    }


def main_name_experiment():
    return {
        "this module": __name__,
        "package": __package__,
        "top-level entry": sys.modules["__main__"].__name__,
    }


def finder_experiment():
    spec = importlib.util.find_spec("collections")
    return {
        "loader": type(spec.loader).__name__,
        "origin": spec.origin,
        "package search locations": spec.submodule_search_locations,
    }


LAB = Lab(
    11,
    "Modules and Imports",
    ("finders", "loaders", "sys.modules", "packages", "__name__", "circular imports"),
    (
        Experiment("Observe module caching", "Does importing json twice execute a new module object?", cache_experiment, "Imports consult sys.modules before loading and executing module code."),
        Experiment("Compare imported and entry modules", "What is __name__ inside this imported lab module?", main_name_experiment, "The entry module is named __main__; imported modules use qualified names."),
        Experiment("Inspect an import specification", "What information exists before a module is executed?", finder_experiment, "A module spec connects the import name to its loader and origin."),
    ),
    (
        "Create two temporary modules with a circular dependency and diagnose the partial initialization.",
        "Delete a safe module from sys.modules, re-import it and compare identities.",
    ),
)

