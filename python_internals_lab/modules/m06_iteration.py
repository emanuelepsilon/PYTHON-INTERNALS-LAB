import inspect

from python_internals_lab.core import Experiment, Lab


def iterator_experiment():
    events = []

    class Counter:
        def __init__(self, stop):
            self.current = 0
            self.stop = stop

        def __iter__(self):
            events.append("iter")
            return self

        def __next__(self):
            events.append(("next", self.current))
            if self.current >= self.stop:
                raise StopIteration
            value = self.current
            self.current += 1
            return value

    values = list(Counter(3))
    return {"values": values, "protocol events": events}


def generator_experiment():
    def powers():
        value = 2
        yield value
        value **= 2
        yield value

    generator = powers()
    states = [inspect.getgeneratorstate(generator)]
    first = next(generator)
    states.append(inspect.getgeneratorstate(generator))
    second = next(generator)
    try:
        next(generator)
    except StopIteration:
        pass
    states.append(inspect.getgeneratorstate(generator))
    return {"yielded": [first, second], "states": states}


LAB = Lab(
    6,
    "Iterators and Generators",
    ("iterable", "iterator", "iter", "next", "yield", "suspension"),
    (
        Experiment("Expand a for loop", "How many next calls occur for three produced values?", iterator_experiment, "A for loop obtains an iterator and calls next until StopIteration."),
        Experiment("Observe generator suspension", "What state exists before, between and after yields?", generator_experiment, "A generator preserves its frame while suspended at yield."),
    ),
    (
        "Write a generator with send() and inspect its suspended local variables.",
        "Build a restartable iterable whose __iter__ creates a fresh iterator.",
    ),
)

