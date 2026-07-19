import gc
import sys
import weakref

from python_internals_lab.core import Experiment, Lab


def aliasing_experiment():
    first = [1, 2]
    second = first
    second.append(3)
    copied = first.copy()
    return {
        "first": first,
        "second": second,
        "same identity": first is second,
        "copy equal": copied == first,
        "copy identical": copied is first,
    }


def lifetime_experiment():
    class Payload:
        pass

    value = Payload()
    reference = weakref.ref(value)
    count_with_probe = sys.getrefcount(value)
    del value
    gc.collect()
    return {
        "refcount included temporary probe": count_with_probe,
        "object alive after last strong reference": reference() is not None,
    }


def cycle_experiment():
    class Node:
        pass

    left, right = Node(), Node()
    left.other, right.other = right, left
    left_ref, right_ref = weakref.ref(left), weakref.ref(right)
    del left, right
    collected = gc.collect()
    return {
        "collector reported": collected,
        "left alive": left_ref() is not None,
        "right alive": right_ref() is not None,
    }


LAB = Lab(
    2,
    "Names, Variables and Memory",
    ("references", "identity", "mutability", "refcounts", "garbage collection"),
    (
        Experiment("Assignment aliases an object", "Will appending through second change first?", aliasing_experiment, "Names bind to objects; assignment does not copy the object."),
        Experiment("Observe object lifetime", "Does a weak reference keep its object alive?", lifetime_experiment, "Weak references observe lifetime without adding ownership."),
        Experiment("Collect a reference cycle", "Can reference counting alone release the two nodes?", cycle_experiment, "The cyclic collector complements immediate reference counting."),
    ),
    (
        "Build a nested list and compare shallow copy with deepcopy.",
        "Predict the identities produced by tuple, list and string operations.",
    ),
)

