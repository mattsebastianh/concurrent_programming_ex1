import time

def task(name, delay):
    """
    Synchronous task that prints the start and end of the task, 
    along with the task name and waits for the specified delay.

    Args:
        name (str): The name of the task.
        delay (float): The delay in seconds.
    """
    print(f"Start {name}")
    time.sleep(delay)  # blocking sleep
    print(f"End {name}")

def main():
    """
    Main entry point of the sequential program.

    This function creates three sequential tasks and runs them one after the other.
    The total time taken to complete all tasks is printed to the console.

    """
    s = time.perf_counter()  # start time measurement
    task("A", 1)
    task("B", 1)
    task("C", 1)
    e = time.perf_counter()  # end time measurement
    # print(f"Total time: {e - s}")
    print(f"Total time: {e - s:.2f} seconds")

if __name__ == "__main__":
    main()