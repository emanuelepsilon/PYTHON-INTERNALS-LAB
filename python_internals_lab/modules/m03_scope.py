import dis

from python_internals_lab.core import Experiment, Lab


GLOBAL_VALUE = "global"


def legb_experiment():
    value = "enclosing"

    def inner():
        local = "local"
        return local, value, GLOBAL_VALUE, len.__module__

    return dict(zip(("local", "enclosing", "global", "builtin owner"), inner()))


def closure_experiment():
    total = 0

    def add(amount):
        nonlocal total
        total += amount
        return total

    results = [add(2), add(5)]
    return {
        "results": results,
        "free variables": add.__code__.co_freevars,
        "cell contents": [cell.cell_contents for cell in add.__closure__],
        "closure bytecode": [item.opname for item in dis.get_instructions(add)],
    }


LAB = Lab(
    3,
    "LEGB Scope",
    ("local", "enclosing", "global", "builtins", "closures", "cells"),
    (
        Experiment("Resolve one name from every scope", "In which order does Python search for each returned name?", legb_experiment, "Name lookup follows local, enclosing, global and builtins scopes."),
        Experiment("Mutate an enclosing cell", "Where does total live after outer() has returned?", closure_experiment, "A closure preserves cells required by its free variables."),
    ),
    (
        "Remove nonlocal and explain the resulting UnboundLocalError.",
        "Create three closures in a loop, observe late binding, then fix it.",
    ),
)

