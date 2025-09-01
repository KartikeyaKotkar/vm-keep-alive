import os

def perform_disk_io():
    file_path = "temp_io_test.txt"
    test_content = "This is a simple test for disk I/O activity."
    print("Starting disk I/O task...")

    try:
        with open(file_path, "w") as f:
            f.write(test_content * 100) # Write about 5KB
        print(f"Wrote to {file_path}.")

        with open(file_path, "r") as f:
            content = f.read()
        print(f"Read {len(content)} bytes from {file_path}.")

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"Deleted {file_path}.")
    
    print("Disk I/O task finished.")

if __name__ == "__main__":
    perform_disk_io()