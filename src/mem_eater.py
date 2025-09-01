import time

def consume_memory():
    print("Starting memory task...")
    mem_hog = bytearray(10 * 1024 * 1024)
    print("Allocated ~10MB of memory.")
    time.sleep(1) # Hold memory for 1 second
    del mem_hog # Release the memory
    print("Memory task finished.")

if __name__ == "__main__":
    consume_memory()