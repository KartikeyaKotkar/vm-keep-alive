import subprocess

def check_network():
    # Use Google's public DNS server for the ping test
    target_host = "8.8.8.8"
    print(f"Starting network task (pinging {target_host})...")

    try:
        # -c 1 sends only one packet
        result = subprocess.run(
            ["ping", "-c", "1", target_host],
            check=True,
            capture_output=True,
            text=True,
            timeout=10
        )
        print(f"Ping successful:\n{result.stdout.strip()}")
    except FileNotFoundError:
        print("Error: 'ping' command not found. Is it installed?")
    except subprocess.TimeoutExpired:
        print("Error: Ping command timed out.")
    except subprocess.CalledProcessError as e:
        print(f"Error during ping: {e.stderr}")
    
    print("Network task finished.")


if __name__ == "__main__":
    check_network()