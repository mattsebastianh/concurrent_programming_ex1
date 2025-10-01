import asyncio
import time

async def task(name, delay):
    """
    Asynchronous task that prints the start and end of the task, 
    along with the task name and waits for the specified delay.

    Args:
        name (str): The name of the task.
        delay (float): The delay in seconds.
    """
    print(f"Start {name}")
    await asyncio.sleep(delay)  # non-blocking sleep
    print(f"End {name}")

async def main():
    """
    Main entry point of the asynchronous program.

    This function creates three asynchronous tasks and runs them concurrently
    using asyncio.gather(). The total time taken to complete all tasks
    is printed to the console.

    """
    s = time.perf_counter()
    await asyncio.gather(  # run tasks concurrently
        task("A", 1),
        task("B", 1),
        task("C", 1),
    )
    e = time.perf_counter()
    # print(f"Total time: {e - s}")
    print(f"Total time: {e - s:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())