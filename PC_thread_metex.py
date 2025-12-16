import threading
import time

BUFFER_SIZE = 5
buffer = []
mutex = threading.Lock()

def producer():
    for item in range(1, 6):

        while len(buffer) == BUFFER_SIZE:
            pass  # busy wait

        mutex.acquire()
        buffer.append(item)
        print(f"Producer produced item {item}")
        mutex.release()

        time.sleep(1)

def consumer():
    for _ in range(5):

        while len(buffer) == 0:
            pass  # busy wait

        mutex.acquire()
        item = buffer.pop(0)
        print(f"Consumer consumed item {item}")
        mutex.release()

        time.sleep(1)

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)

p.start()
c.start()

p.join()
c.join()
