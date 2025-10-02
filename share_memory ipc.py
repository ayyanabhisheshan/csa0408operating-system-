from multiprocessing import Process, shared_memory
import time

# Writer process
def writer():
    print("[Writer] Creating shared memory...")
    shm = shared_memory.SharedMemory(create=True, size=10)  # 10 bytes
    # Write data into shared memory
    shm.buf[:5] = b'HELLO'
    print("[Writer] Written HELLO into shared memory.")
    time.sleep(3)  # keep memory alive so reader can access
    shm.close()
    shm.unlink()   # free the shared memory

# Reader process
def reader():
    time.sleep(1)  # wait for writer
    print("\n[Reader] Attaching to shared memory...")
    shm = shared_memory.SharedMemory(name="psm_12345")  # name must match writer
    data = bytes(shm.buf[:5]).decode()
    print("[Reader] Read from shared memory:", data)
    shm.close()

if __name__ == "__main__":
    # Create shared memory segment with a specific name
    shm = shared_memory.SharedMemory(create=True, size=10, name="psm_12345")
    shm.close()  # initial cleanup, processes will reopen by name

    p1 = Process(target=writer)
    p2 = Process(target=reader)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("\n[Main] Shared memory IPC completed.")
