import threading
import time

read_count = 0

mutex = threading.Lock()       # Protects read_count
write_lock = threading.Lock()  # Ensures exclusive writing

def reader(reader_id):
    global read_count

    # Entry section
    mutex.acquire()
    read_count += 1
    if read_count == 1:
        write_lock.acquire()   # First reader blocks writers
    mutex.release()

    # Critical section
    print(f"Reader {reader_id} is reading")
    time.sleep(1)

    # Exit section
    mutex.acquire()
    read_count -= 1
    if read_count == 0:
        write_lock.release()   # Last reader allows writers
    mutex.release()

def writer(writer_id):
    # Entry section
    write_lock.acquire()

    # Critical section
    print(f"Writer {writer_id} is writing")
    time.sleep(1)

    # Exit section
    write_lock.release()

def main():
    readers = []
    writers = []

    # Create reader threads
    for i in range(1, 4):
        readers.append(threading.Thread(target=reader, args=(i,)))

    # Create writer threads
    for i in range(1, 3):
        writers.append(threading.Thread(target=writer, args=(i,)))

    # Start readers
    for r in readers:
        r.start()

    # Start writers
    for w in writers:
        w.start()

    # Wait for readers
    for r in readers:
        r.join()

    # Wait for writers
    for w in writers:
        w.join()

if __name__ == "__main__":
    main()
