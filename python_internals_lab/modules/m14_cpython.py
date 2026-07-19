import dis
import gc
import platform
import sys

from python_internals_lab.core import Experiment, Lab


def implementation_experiment():
    return {
        "implementation": sys.implementation.name,
        "version": platform.python_version(),
        "cache tag": sys.implementation.cache_tag,
        "pointer width": 64 if sys.maxsize > 2**32 else 32,
        "gc thresholds": gc.get_threshold(),
    }


def object_size_experiment():
    empty_list = []
    eight_items = list(range(8))
    return {
        "integer bytes": sys.getsizeof(1),
        "empty list bytes": sys.getsizeof(empty_list),
        "eight-item list bytes": sys.getsizeof(eight_items),
        "payload integers counted by list size": False,
        "tracked list": gc.is_tracked(eight_items),
    }


def specialization_experiment():
    def add(left, right):
        return left + right

    for _ in range(10_000):
        add(1, 2)
    instructions = list(dis.get_instructions(add, adaptive=True, show_caches=True))
    return {"adaptive operations": [instruction.opname for instruction in instructions]}


LAB = Lab(
    14,
    "CPython Internals",
    ("implementation", "object headers", "allocator", "GC", "adaptive bytecode"),
    (
        Experiment("Identify the runtime", "Which observations are CPython details rather than language guarantees?", implementation_experiment, "Python defines language behavior; CPython supplies one concrete runtime implementation."),
        Experiment("Measure shallow object size", "Does list size include the integer objects it references?", object_size_experiment, "getsizeof reports the immediate object allocation, not the full reachable graph."),
        Experiment("Warm up adaptive bytecode", "Can repeated integer calls specialize a generic add operation?", specialization_experiment, "Modern CPython adapts selected bytecode instructions using runtime type feedback."),
    ),
    (
        "Compare getsizeof for tuples, lists, dictionaries and their reachable contents.",
        "Disassemble the same function before and after warm-up.",
    ),
)

