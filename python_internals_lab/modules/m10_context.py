from contextlib import contextmanager

from python_internals_lab.core import Experiment, Lab


def class_context_experiment():
    events = []

    class Transaction:
        def __enter__(self):
            events.append("begin")
            return self

        def __exit__(self, error_type, error, traceback):
            events.append("rollback" if error_type else "commit")
            return error_type is KeyError

    with Transaction():
        events.append("work")
        raise KeyError("suppressed")
    events.append("continued")
    return events


def generator_context_experiment():
    events = []

    @contextmanager
    def managed_resource():
        events.append("acquire")
        try:
            yield "resource"
        finally:
            events.append("release")

    with managed_resource() as resource:
        events.append(("use", resource))
    return events


LAB = Lab(
    10,
    "Context Managers",
    ("with", "__enter__", "__exit__", "cleanup", "suppression", "contextlib"),
    (
        Experiment("Suppress one exception type", "What must __exit__ return to suppress KeyError?", class_context_experiment, "The context manager receives exception details and decides whether propagation continues."),
        Experiment("Build one from a generator", "Which side of yield performs cleanup?", generator_context_experiment, "contextmanager maps setup and teardown around one suspended yield."),
    ),
    (
        "Build a timer context manager that records elapsed time even on failure.",
        "Use ExitStack to manage a dynamic number of resources.",
    ),
)

