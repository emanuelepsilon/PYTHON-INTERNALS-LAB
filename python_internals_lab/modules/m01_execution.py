import dis
import inspect

from python_internals_lab.core import Experiment, Lab


def bytecode_experiment():
    def kinetic_energy(mass, velocity):
        return 0.5 * mass * velocity**2

    instructions = list(dis.get_instructions(kinetic_energy))
    return {
        "source parameters": kinetic_energy.__code__.co_varnames,
        "constants": kinetic_energy.__code__.co_consts,
        "bytecode operations": [item.opname for item in instructions],
        "result": kinetic_energy(2, 3),
    }


def frame_experiment():
    def inner(value):
        frame = inspect.currentframe()
        return {
            "function": frame.f_code.co_name,
            "locals": dict(frame.f_locals),
            "caller": frame.f_back.f_code.co_name,
        }

    def outer():
        return inner(42)

    return outer()


LAB = Lab(
    1,
    "Python Execution Model",
    ("source", "bytecode", "code objects", "frames", "call stack"),
    (
        Experiment(
            "Source becomes instructions",
            "Which operations will appear for exponentiation and multiplication?",
            bytecode_experiment,
            "A function stores compiled instructions and metadata in its code object.",
        ),
        Experiment(
            "Inspect a live stack frame",
            "Which names exist in inner(), and which frame called it?",
            frame_experiment,
            "Each call creates a frame containing code, locals and a link to its caller.",
        ),
    ),
    (
        "Add a third nested function and reconstruct the complete f_back chain.",
        "Disassemble a loop and explain every jump instruction.",
    ),
)

