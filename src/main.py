import subprocess
import time
from datetime import datetime

SLEEP_INTERVAL_SECONDS = 600  # 10 minutes
LOG_FILE = "vm_keep_alive.log"

def log_message(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    print(log_entry.strip())
    with open(LOG_FILE, "a") as f:
        f.write(log_entry)

def run_script(script_name):
    try:
        log_message(f"Running {script_name}...")
        subprocess.run(["python3", script_name], check=True, capture_output=True, text=True)
        log_message(f"Successfully finished {script_name}.")
    except subprocess.CalledProcessError as e:
        log_message(f"Error running {script_name}: {e.stderr}")
    except FileNotFoundError:
        log_message(f"Error: {script_name} not found.")

if __name__ == "__main__":
    log_message("--- VM Keep-Alive Script Started ---")
    scripts_to_run = [
        "cpu_eater.py",
        "mem_eater.py",
        "disk_io.py",
        "network_check.py"
    ]

    while True:
        log_message("Starting new activity cycle...")
        for script in scripts_to_run:
            run_script(script)
            time.sleep(2) # Small delay between scripts

        log_message(f"Cycle complete. Sleeping for {SLEEP_INTERVAL_SECONDS} seconds...")
        time.sleep(SLEEP_INTERVAL_SECONDS)