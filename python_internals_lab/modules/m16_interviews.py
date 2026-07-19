from python_internals_lab.core import Experiment, Lab


def semantics_question():
    matrix = [[0] * 2] * 3
    matrix[0][0] = 7
    return {"result": matrix, "identity check": matrix[0] is matrix[1]}


def closure_question():
    functions = [lambda: value for value in range(3)]
    fixed = [lambda value=value: value for value in range(3)]
    return {"late-bound": [function() for function in functions], "captured defaults": [function() for function in fixed]}


def protocol_question():
    class ContainsOnly:
        def __contains__(self, item):
            return item == "python"

    instance = ContainsOnly()
    return {"python present": "python" in instance, "java present": "java" in instance}


def finally_question():
    def surprising_return():
        try:
            return "try"
        finally:
            return "finally"

    return {"returned": surprising_return()}


LAB = Lab(
    16,
    "Interview Mastery",
    ("prediction", "explanation", "tradeoffs", "implementation", "testing"),
    (
        Experiment("Repeated inner lists", "Predict matrix after one nested mutation and explain every identity involved.", semantics_question, "Sequence repetition copies references, not the referenced mutable objects."),
        Experiment("Closures created in a loop", "Predict both result lists before running them.", closure_question, "Closures read cells at call time; default arguments capture values when def executes."),
        Experiment("Membership protocol", "Can an object support in without being iterable?", protocol_question, "Membership first dispatches to __contains__ when it exists."),
        Experiment("Return inside finally", "Which return value wins, and why is this design dangerous?", finally_question, "A control-flow action in finally can replace an active return or exception."),
    ),
    (
        "Explain is versus == without using the words same or equal until your final sentence.",
        "Implement a restartable iterable and defend its design in an interview.",
        "Diagnose a deadlock involving two locks and propose a lock-ordering rule.",
        "Explain when processes outperform threads and include serialization cost.",
        "Design tests for a descriptor, generator and context manager.",
    ),
)

