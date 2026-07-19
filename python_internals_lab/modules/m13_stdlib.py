import heapq
import itertools
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass
from enum import Enum, auto
from functools import partial, reduce

from python_internals_lab.core import Experiment, Lab


def collections_experiment():
    queue = deque(["first", "second"])
    queue.appendleft("urgent")
    grouped = defaultdict(list)
    for language, area in [("Python", "AI"), ("C", "systems"), ("Python", "data")]:
        grouped[language].append(area)
    return {
        "deque removal": queue.popleft(),
        "frequencies": Counter("mississippi").most_common(3),
        "grouped values": dict(grouped),
    }


def algorithms_experiment():
    pairs = list(itertools.combinations(["A", "B", "C"], 2))
    smallest = heapq.nsmallest(3, [8, 2, 5, 1, 9, 3])
    multiply_by_ten = partial(lambda factor, value: factor * value, 10)
    product = reduce(lambda left, right: left * right, [1, 2, 3, 4])
    return {"combinations": pairs, "three smallest": smallest, "partial": multiply_by_ten(7), "reduced product": product}


def modeling_experiment():
    class Status(Enum):
        READY = auto()
        RUNNING = auto()

    @dataclass(frozen=True)
    class Job:
        name: str
        status: Status = Status.READY

    job = Job("evaluation")
    return {"dataclass": asdict(job), "enum identity": job.status is Status.READY, "hashable": hash(job)}


LAB = Lab(
    13,
    "Python Standard Library",
    ("collections", "itertools", "functools", "heapq", "dataclasses", "enum"),
    (
        Experiment("Use purpose-built containers", "Why are deque, Counter and defaultdict clearer than manual bookkeeping?", collections_experiment, "Specialized containers encode common operations and their performance assumptions."),
        Experiment("Compose iterator and functional tools", "Which results are lazy, heap-based or reduced into one value?", algorithms_experiment, "The standard library provides tested building blocks for recurring algorithmic patterns."),
        Experiment("Model explicit data and state", "What behavior does frozen=True add to Job?", modeling_experiment, "Dataclasses generate data-model methods while enums provide stable symbolic identities."),
    ),
    (
        "Implement a priority scheduler using heapq and an increasing tie-breaker.",
        "Build a lazy data pipeline using itertools without materializing intermediates.",
        "Explore pathlib, contextlib, typing, abc and weakref in a small resource manager.",
    ),
)

