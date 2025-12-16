import threading
import time

BUFFER_SIZE = 5
buffer = []

empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Lock()

def producer():
    for item in range(1, 6):
        empty.acquire()
        mutex.acquire()

        buffer.append(item)
        print(f"Producer produced item {item}")

        mutex.release()
        full.release()
        time.sleep(1)

def consumer():
    for _ in range(5):
        full.acquire()
        mutex.acquire()

        item = buffer.pop(0)
        print(f"Consumer consumed item {item}")

        mutex.release()
        empty.release()
        time.sleep(1)

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)

p.start()
c.start()

p.join()
c.join()
