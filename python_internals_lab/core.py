from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


Observation = dict[str, object] | list[object] | tuple[object, ...] | object


@dataclass(frozen=True)
class Experiment:
    title: str
    prediction: str
    run: Callable[[], Observation]
    takeaway: str


@dataclass(frozen=True)
class Lab:
    number: int
    title: str
    concepts: tuple[str, ...]
    experiments: tuple[Experiment, ...]
    challenges: tuple[str, ...]


def _print_observation(value: Observation) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            print(f"  {key}: {item!r}")
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            print(f"  {item!r}")
        return
    print(f"  {value!r}")


def run_lab(lab: Lab, interactive: bool = False) -> None:
    print(f"\nModule {lab.number}: {lab.title}")
    print("=" * (10 + len(lab.title)))
    print("Concepts: " + ", ".join(lab.concepts))

    for index, experiment in enumerate(lab.experiments, start=1):
        print(f"\n[{index}] {experiment.title}")
        print(f"Predict: {experiment.prediction}")
        if interactive:
            input("Write or say your prediction, then press Enter to run... ")
        try:
            result = experiment.run()
        except Exception as error:
            result = {
                "raised": type(error).__name__,
                "message": str(error),
            }
        print("Observe:")
        _print_observation(result)
        print(f"Why it matters: {experiment.takeaway}")

    print("\nChallenges")
    for index, challenge in enumerate(lab.challenges, start=1):
        print(f"  {index}. {challenge}")

