import time

def consume_cpu():
    """Performs a basic calculation to generate CPU load."""
    print("Starting CPU task...")
    start_time = time.time()
    result = 0
    for i in range(500000):
        result += i
    end_time = time.time()
    print(f"CPU task finished in {end_time - start_time:.4f} seconds.")

if __name__ == "__main__":
    consume_cpu()