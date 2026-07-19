import inspect

from python_internals_lab.core import Experiment, Lab


def defaults_experiment():
    def append_item(item, bucket=[]):
        bucket.append(item)
        return list(bucket)

    return {
        "first call": append_item("a"),
        "second call": append_item("b"),
        "stored defaults": append_item.__defaults__,
    }


def binding_experiment():
    def function(a: int, /, b: int = 2, *, scale: float = 1.0) -> float:
        return (a + b) * scale

    signature = inspect.signature(function)
    bound = signature.bind(3, b=4, scale=0.5)
    return {
        "function is object": callable(function),
        "signature": str(signature),
        "bound arguments": dict(bound.arguments),
        "annotations": function.__annotations__,
        "result": function(*bound.args, **bound.kwargs),
    }


def decorator_experiment():
    events = []

    def trace(function):
        def wrapper(*args, **kwargs):
            events.append((function.__name__, args, kwargs))
            return function(*args, **kwargs)
        return wrapper

    @trace
    def square(value):
        return value * value

    result = square(6)
    return {"result": result, "events": events, "actual callable": square.__name__}


LAB = Lab(
    4,
    "Functions",
    ("function objects", "binding", "defaults", "annotations", "decorators"),
    (
        Experiment("Mutable default state", "Are defaults created per call or when def executes?", defaults_experiment, "Default objects are stored on the function and reused."),
        Experiment("Inspect parameter binding", "How are positional-only and keyword-only arguments represented?", binding_experiment, "A signature defines the binding contract before the function body runs."),
        Experiment("A decorator replaces a callable", "What object does square refer to after decoration?", decorator_experiment, "Decorator syntax rebinds the function name to the decorator result."),
    ),
    (
        "Repair the mutable default using None and explain why it works.",
        "Use functools.wraps and observe which metadata it restores.",
    ),
)

