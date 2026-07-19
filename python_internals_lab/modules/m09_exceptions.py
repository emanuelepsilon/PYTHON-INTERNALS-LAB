from python_internals_lab.core import Experiment, Lab


def unwinding_experiment():
    events = []

    def inner():
        events.append("inner entered")
        try:
            raise ValueError("invalid sample")
        finally:
            events.append("inner finally")

    def outer():
        try:
            inner()
        except ValueError as error:
            events.append(("outer caught", str(error)))
        else:
            events.append("outer else")
        finally:
            events.append("outer finally")

    outer()
    return events


def chaining_experiment():
    try:
        try:
            int("not-a-number")
        except ValueError as original:
            raise RuntimeError("conversion failed") from original
    except RuntimeError as error:
        return {
            "raised": type(error).__name__,
            "cause": type(error.__cause__).__name__,
            "context": type(error.__context__).__name__,
        }


LAB = Lab(
    9,
    "Exceptions",
    ("hierarchy", "propagation", "stack unwinding", "else", "finally", "chaining"),
    (
        Experiment("Trace stack unwinding", "Which finally block runs before the exception is caught?", unwinding_experiment, "Unwinding executes cleanup while searching outward for a matching handler."),
        Experiment("Inspect an explicit cause", "How are the original and replacement exceptions connected?", chaining_experiment, "Exception chaining preserves causal debugging information."),
    ),
    (
        "Raise inside a finally block and inspect which exception survives.",
        "Design a small custom exception hierarchy for a data pipeline.",
    ),
)

