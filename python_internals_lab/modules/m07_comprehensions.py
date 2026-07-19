from python_internals_lab.core import Experiment, Lab


def evaluation_experiment():
    events = []

    def record(label, value):
        events.append((label, value))
        return value

    result = [record("output", x * 10) for x in range(5) if record("filter", x % 2 == 0)]
    return {"result": result, "evaluation events": events}


def scope_experiment():
    x = "outer"
    values = [x * x for x in range(3)]
    return {"values": values, "x after comprehension": x}


def laziness_experiment():
    events = []

    def source():
        for value in range(3):
            events.append(("produce", value))
            yield value

    expression = (value * 2 for value in source())
    before = list(events)
    first = next(expression)
    after_one = list(events)
    rest = list(expression)
    return {"before iteration": before, "first": first, "after one": after_one, "rest": rest, "final events": events}


LAB = Lab(
    7,
    "Comprehensions",
    ("evaluation order", "nested scope", "filters", "generator expressions"),
    (
        Experiment("Trace filter and output order", "Does the output expression run before or after the condition?", evaluation_experiment, "The iterable and filter decide whether the output expression runs."),
        Experiment("Test comprehension scope", "Does the loop variable replace the outer x?", scope_experiment, "Python 3 comprehensions execute in their own implicit scope."),
        Experiment("Compare eager and lazy construction", "Does creating a generator expression consume its source?", laziness_experiment, "Generator expressions defer work until iteration requests values."),
    ),
    (
        "Trace a two-level comprehension and write its equivalent nested loops.",
        "Measure the peak memory of a list comprehension and generator expression.",
    ),
)

