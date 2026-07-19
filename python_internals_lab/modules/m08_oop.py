from python_internals_lab.core import Experiment, Lab


def descriptor_experiment():
    events = []

    class Positive:
        def __set_name__(self, owner, name):
            self.storage_name = f"_{name}"
            events.append(("set_name", owner.__name__, name))

        def __get__(self, instance, owner):
            events.append(("get", instance is None))
            if instance is None:
                return self
            return getattr(instance, self.storage_name)

        def __set__(self, instance, value):
            events.append(("set", value))
            if value <= 0:
                raise ValueError("value must be positive")
            setattr(instance, self.storage_name, value)

    class Particle:
        mass = Positive()

        def __init__(self, mass):
            self.mass = mass

    particle = Particle(3)
    return {"mass": particle.mass, "instance dictionary": particle.__dict__, "events": events}


def mro_experiment():
    events = []

    class Root:
        def process(self):
            events.append("Root")

    class Left(Root):
        def process(self):
            events.append("Left")
            super().process()

    class Right(Root):
        def process(self):
            events.append("Right")
            super().process()

    class Child(Left, Right):
        def process(self):
            events.append("Child")
            super().process()

    Child().process()
    return {"MRO": [cls.__name__ for cls in Child.__mro__], "cooperative calls": events}


LAB = Lab(
    8,
    "Object-Oriented Python",
    ("attributes", "descriptors", "properties", "inheritance", "MRO", "super"),
    (
        Experiment("Trace managed attributes", "Does mass live under the public attribute name?", descriptor_experiment, "Descriptors participate in attribute lookup and can manage storage and validation."),
        Experiment("Follow cooperative super", "Which method follows Left.process in the diamond?", mro_experiment, "super follows the runtime MRO rather than a hard-coded parent."),
    ),
    (
        "Turn Positive into a reusable typed descriptor.",
        "Create a diamond hierarchy that breaks when one class omits super().",
    ),
)

