from multiprocessing import Process
import time
import math

def cpu_task(n):
    """
    Perform a CPU-bound (parallel processing) task that simulates a calculation of the square root
    of a large number of values.

    Args:
        n (int): A number used to offset the calculation.

    Returns:
        None
    """
    st = time.perf_counter()
    print(f"Start CPU task {n}")
    # simulate CPU-bound work
    s = 0
    for i in range(10_000_000):  # simulate a large number of calculations
        s += math.sqrt(i + n)
    print(f"End CPU task {n}, result {s:.0f}")
    et = time.perf_counter()
    # print(f"Total time: {et - st}")
    print(f"Total time: {et - st:.2f} seconds")

if __name__ == "__main__":
    procs = []
    for i in range(3):
        p = Process(target=cpu_task, args=(i,))
        p.start()
        procs.append(p)
    for p in procs:
        p.join()