import psutil
import subprocess
import logging

LOG_FILE = "/tmp/system_log.txt"

# Конфіг логування
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def main():
    # CPU
    cpu_usage = psutil.cpu_percent(interval=1)

    # RAM
    ram_usage = psutil.virtual_memory().percent

    # Disk
    disk_free = psutil.disk_usage('/').free

    # Processes count
    process_count = len(psutil.pids())

    # Uptime (через subprocess)
    result = subprocess.run(
        ["uptime"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=True
    )
    uptime_info = result.stdout.strip()

    # Логування
    logging.info(f"CPU usage: {cpu_usage}%")
    logging.info(f"RAM usage: {ram_usage}%")
    logging.info(f"Disk free: {disk_free} bytes")
    logging.info(f"Processes: {process_count}")
    logging.info(f"Uptime: {uptime_info}")

if __name__ == "__main__":
    main()
