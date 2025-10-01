import threading
import time

def task(name, delay):
    """
    Synchronous task that prints the start and end of the task, 
    along with the task name and waits for the specified delay.

    Args:
        name (str): The name of the task.
        delay (float): The delay in seconds.
    """
    s = time.perf_counter()
    print(f"Start {name}")
    time.sleep(delay)  # blocking sleep, but other threads run concurrently
    print(f"End {name}")
    e = time.perf_counter()
    # print(f"Total time: {e - s}")
    print(f"Total time: {e - s:.2f} seconds")

threads = []
for n in ("A", "B", "C"):  # create 3 threads
    t = threading.Thread(target=task, args=(n, 1))  # create a thread
    t.start()  # start the thread
    threads.append(t)  # add the thread to the list

# Wait for all threads to finish before exiting the main program
for t in threads:
    t.join()
