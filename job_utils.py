import time
import subprocess
from .settings import BACKOFF_BASE

def exponential_backoff(retries):
    delay = BACKOFF_BASE ** retries
    print(f"Retrying after {delay} seconds...")
    time.sleep(delay)

def execute_command(command):
    try:
        print(f"Executing: {command}")
        subprocess.run(command, shell=True, check=True)
        print("Command executed successfully")
        return True
    except subprocess.CalledProcessError:
        print("Command failed")
        return False
