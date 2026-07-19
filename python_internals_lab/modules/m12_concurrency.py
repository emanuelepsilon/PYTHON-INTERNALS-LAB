import asyncio
import os
import pickle
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from python_internals_lab.core import Experiment, Lab


def thread_experiment():
    events = []
    lock = threading.Lock()

    def worker(number):
        time.sleep(0.03)
        with lock:
            events.append((number, threading.current_thread().name))

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(worker, range(3)))
    return {"elapsed seconds": round(time.perf_counter() - start, 3), "events": sorted(events)}


def asyncio_experiment():
    async def worker(number):
        await asyncio.sleep(0.03)
        return number

    async def run():
        start = time.perf_counter()
        values = await asyncio.gather(*(worker(i) for i in range(3)))
        return values, round(time.perf_counter() - start, 3)

    values, elapsed = asyncio.run(run())
    return {"results": values, "elapsed seconds": elapsed}


def process_boundary_experiment():
    payload = {"values": [1, 2, 3], "origin process": os.getpid()}
    encoded = pickle.dumps(payload)
    restored = pickle.loads(encoded)
    return {
        "serialized bytes": len(encoded),
        "equal after boundary": restored == payload,
        "same identity": restored is payload,
    }


LAB = Lab(
    12,
    "Concurrency",
    ("threads", "GIL", "locks", "process boundaries", "asyncio", "event loop"),
    (
        Experiment("Overlap blocking waits with threads", "Will three 30 ms waits take about 30 ms or 90 ms?", thread_experiment, "Threads can overlap waiting even though the GIL limits parallel Python bytecode."),
        Experiment("Schedule cooperative coroutines", "What allows all three coroutines to progress on one thread?", asyncio_experiment, "await yields control to the event loop while an operation is incomplete."),
        Experiment("Observe a process data boundary", "Does serialization preserve object identity?", process_boundary_experiment, "Processes have separate memory and commonly exchange serialized values."),
    ),
    (
        "Create a deliberate race condition, then repair it with a Lock.",
        "Benchmark a CPU-bound task with threads and ProcessPoolExecutor.",
        "Rewrite a sequential sleep workflow with asyncio tasks.",
    ),
)

