import copy
import timeit
import tracemalloc
from functools import lru_cache

from python_internals_lab.core import Experiment, Lab


def timing_experiment():
    list_time = timeit.timeit("sum([x*x for x in range(100)])", number=2_000)
    generator_time = timeit.timeit("sum(x*x for x in range(100))", number=2_000)
    return {"list seconds": round(list_time, 4), "generator seconds": round(generator_time, 4), "faster in this run": "list" if list_time < generator_time else "generator"}


def allocation_experiment():
    tracemalloc.start()
    values = [number * number for number in range(20_000)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {"items": len(values), "current bytes": current, "peak bytes": peak}


def cache_experiment():
    calls = 0

    @lru_cache(maxsize=None)
    def fibonacci(number):
        nonlocal calls
        calls += 1
        if number < 2:
            return number
        return fibonacci(number - 1) + fibonacci(number - 2)

    result = fibonacci(30)
    return {"result": result, "actual function calls": calls, "cache": fibonacci.cache_info()}


def copying_experiment():
    original = [[1], [2]]
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)
    original[0].append(9)
    return {"original": original, "shallow": shallow, "deep": deep, "shared nested identity": original[0] is shallow[0]}


LAB = Lab(
    15,
    "Performance",
    ("timeit", "tracemalloc", "caching", "shallow copy", "deep copy"),
    (
        Experiment("Benchmark equivalent computations", "Is the lazy form automatically faster?", timing_experiment, "Performance claims require measurement; laziness primarily changes allocation behavior."),
        Experiment("Trace allocations", "How much memory does the list retain and peak at?", allocation_experiment, "tracemalloc attributes Python allocations and captures peak usage."),
        Experiment("Observe memoization", "How many unique Fibonacci inputs are actually computed?", cache_experiment, "Caching trades memory for avoiding repeated pure computation."),
        Experiment("Compare copying depth", "Which copy shares the nested lists?", copying_experiment, "Shallow copy duplicates one container level; deep copy recursively copies reachable state."),
    ),
    (
        "Profile a slow script with cProfile and optimize the measured bottleneck.",
        "Measure peak memory for a list and generator pipeline.",
        "Create a bounded lru_cache and observe eviction behavior.",
    ),
)

