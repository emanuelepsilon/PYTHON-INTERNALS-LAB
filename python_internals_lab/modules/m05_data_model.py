from python_internals_lab.core import Experiment, Lab


class ProtocolProbe:
    def __init__(self, values):
        self.values = list(values)
        self.events = []

    def __repr__(self):
        self.events.append("__repr__")
        return f"ProtocolProbe({self.values!r})"

    def __len__(self):
        self.events.append("__len__")
        return len(self.values)

    def __getitem__(self, index):
        self.events.append(("__getitem__", index))
        return self.values[index]

    def __contains__(self, value):
        self.events.append(("__contains__", value))
        return value in self.values

    def __call__(self, scale):
        self.events.append(("__call__", scale))
        return [scale * value for value in self.values]


def syntax_dispatch_experiment():
    probe = ProtocolProbe([2, 4, 6])
    results = {
        "len(probe)": len(probe),
        "probe[1]": probe[1],
        "4 in probe": 4 in probe,
        "probe(3)": probe(3),
        "repr(probe)": repr(probe),
    }
    results["dispatch events"] = probe.events
    return results


def construction_experiment():
    events = []

    class Tracked:
        def __new__(cls, value):
            events.append(("new", value))
            return super().__new__(cls)

        def __init__(self, value):
            events.append(("init", value))
            self.value = value

    instance = Tracked(9)
    return {"events": events, "stored value": instance.value}


LAB = Lab(
    5,
    "The Python Data Model",
    ("dunder methods", "protocols", "construction", "syntax dispatch"),
    (
        Experiment("Watch syntax call protocols", "Which dunder method does each expression trigger?", syntax_dispatch_experiment, "Python syntax delegates behavior to named data-model protocols."),
        Experiment("Separate allocation from initialization", "Does __new__ or __init__ run first?", construction_experiment, "__new__ creates the instance; __init__ configures the returned instance."),
    ),
    (
        "Implement __iter__, __next__, __eq__, __hash__ and __bool__ on a new type.",
        "Make __new__ return an object of another class and observe whether __init__ runs.",
    ),
)

