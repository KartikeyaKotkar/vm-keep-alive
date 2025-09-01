# VM Keep-Alive Scripts 🤖

A simple collection of Python scripts designed to generate a minimal, consistent workload on a virtual machine. This is particularly useful for cloud providers' "free tier" offerings (like Oracle Cloud Infrastructure - OCI) that might reclaim idle instances.

## What It Does 🤔

The main script, `main.py`, runs an infinite loop that calls other small scripts to perform the following actions:

* **CPU Usage:** Performs some basic calculations.
* **Memory Usage:** Allocates and then frees a small amount of memory.
* **Disk I/O:** Writes and then deletes a small temporary file.
* **Network Activity:** Pings a reliable external server.

This creates just enough activity to show the VM is "in use" without consuming significant resources.

## How to Use 🚀

1.  **Prerequisites:** Make sure you have Python 3 installed on your VM.
    ```bash
    # For Oracle Linux, Ubuntu, Debian
    sudo apt-get update && sudo apt-get install python3
    ```

2.  **Copy Files:** Place all the following Python files (`.py`) in the same directory on your VM.
    * `main.py`
    * `cpu_eater.py`
    * `mem_eater.py`
    * `disk_io.py`
    * `network_check.py`

3.  **Run the Main Script:** Execute the main script from your terminal. It's best to run it in the background using `nohup`.

    ```bash
    nohup python3 main.py &
    ```
    This command will keep the script running even after you close your SSH session. The `&` puts the process in the background.

4.  **Check the Log:** The script will create a log file named `vm_keep_alive.log` in the same directory. You can check it to see the script's activity.
    ```bash
    tail -f vm_keep_alive.log
    ```

5.  **Stop the Script (If Needed):**
    Find the process ID (PID) and then kill it.
    ```bash
    ps aux | grep main.py
    kill <PID_NUMBER>
    ```

Enjoy your active VM! 🎉