import threading
import time

read_count = 0
mutex = threading.Lock()
wrt = threading.Semaphore(1)

def reader(reader_id):
    global read_count

    with mutex:
        read_count += 1
        if read_count == 1:
            wrt.acquire()

    print(f"Reader {reader_id} is reading")
    time.sleep(1)

    with mutex:
        read_count -= 1
        if read_count == 0:
            wrt.release()

def writer(writer_id):
    wrt.acquire()
    print(f"Writer {writer_id} is writing")
    time.sleep(1)
    wrt.release()

if __name__ == "__main__":
    readers = []
    writers = []

    for i in range(1, 4):
        readers.append(threading.Thread(target=reader, args=(i,)))

    for i in range(1, 3):
        writers.append(threading.Thread(target=writer, args=(i,)))

    for r in readers:
        r.start()

    for w in writers:
        w.start()

    for r in readers:
        r.join()

    for w in writers:
        w.join()
