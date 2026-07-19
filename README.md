# Python Internals Lab

A hands-on laboratory for understanding how Python works beneath its syntax. The experiments focus on CPython execution, objects, scopes, protocols, concurrency, memory, performance and interview reasoning.

Every experiment follows the same loop:

1. Predict what Python will do.
2. Run the experiment.
3. Inspect the observable evidence.
4. Explain the result in your own words.
5. Modify the code and test the explanation.

## Start

```powershell
cd C:\Users\emanu\Desktop\HuggingFace\github_repos\PYTHON-INTERNALS-LAB
python -m python_internals_lab list
python -m python_internals_lab run 1 --interactive
```

Run a module without pauses:

```powershell
python -m python_internals_lab run 6
```

Run the complete suite:

```powershell
python -m python_internals_lab run-all
```

Run the tests:

```powershell
python -m unittest discover -s tests -v
```

## Modules

| # | Module | Main observations |
|---:|---|---|
| 1 | Execution model | Bytecode, code objects, frames and the call stack |
| 2 | Names and memory | References, identity, copying, refcounts and collection |
| 3 | LEGB scope | Name lookup, closures, cells, `global` and `nonlocal` |
| 4 | Functions | Function objects, binding, defaults, annotations and decorators |
| 5 | Data model | Syntax-driven dunder method dispatch |
| 6 | Iterators and generators | `iter`, `next`, generator suspension and state |
| 7 | Comprehensions | Evaluation order, scope and lazy expressions |
| 8 | Object-oriented Python | Attribute lookup, descriptors, MRO and `super` |
| 9 | Exceptions | Propagation, chaining, stack unwinding and `finally` |
| 10 | Context managers | Resource acquisition, cleanup and suppression |
| 11 | Imports | Module caching, packages, `__name__` and circularity |
| 12 | Concurrency | Threads, processes, asyncio and the GIL |
| 13 | Standard library | High-leverage tools and the abstractions behind them |
| 14 | CPython internals | Adaptive bytecode, object size, GC and implementation details |
| 15 | Performance | Timing, allocation tracing, caching and copying |
| 16 | Interview mastery | Prediction questions and implementation challenges |

## Working Method

Do not memorize the printed answer. Change one detail after each run and predict the effect before executing it. Good changes include replacing a list with a tuple, moving a name between scopes, changing an iterator into a generator, or replacing threads with processes.

The repository intentionally uses only the Python standard library so every experiment can be inspected without framework code hiding the mechanics.

