"""
Stage 5: Concurrency and Asyncio

Python offers several ways to achieve concurrency:
- Threading (good for I/O bound tasks, limited by GIL)
- Multiprocessing (good for CPU bound tasks, bypasses GIL)
- Asyncio (single-threaded, event-loop based, great for high I/O concurrency)
"""

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# --- Asyncio Example ---
async def fetch_data(id, delay):
    print(f"Task {id}: Fetching data... (takes {delay}s)")
    await asyncio.sleep(delay)  # Non-blocking sleep
    print(f"Task {id}: Data fetched.")
    return {"id": id, "data": f"Sample {id}"}

async def main_async():
    print("--- 1. Asyncio ---")
    start = time.time()

    # Gather runs tasks concurrently
    results = await asyncio.gather(
        fetch_data(1, 1),
        fetch_data(2, 2),
        fetch_data(3, 1.5)
    )

    end = time.time()
    print(f"Results: {results}")
    print(f"Async took {end - start:.2f} seconds (Expected ~2s, not 4.5s)\n")

# --- ThreadPool / ProcessPool Example ---
def cpu_bound_task(n):
    # Simulating a CPU heavy task
    count = 0
    for i in range(n):
        count += i
    return count

def demonstrate_executors():
    print("--- 2. ThreadPool vs ProcessPool ---")
    n = 5_000_000

    # Threads (Still bound by GIL for CPU tasks, better for I/O like requests)
    start = time.time()
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(cpu_bound_task, [n, n, n]))
    print(f"ThreadPool took {time.time() - start:.2f}s")

    # Processes (Bypasses GIL, true parallelism, higher overhead)
    start = time.time()
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(cpu_bound_task, [n, n, n]))
    print(f"ProcessPool took {time.time() - start:.2f}s\n")

if __name__ == "__main__":
    # Python 3.7+ way to run asyncio programs
    asyncio.run(main_async())

    demonstrate_executors()
