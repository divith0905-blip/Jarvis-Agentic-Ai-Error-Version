"""
Battery Monitor — Logs battery information to a file
Created by Jarvis
"""

import psutil
import datetime
import time
import os

# Configuration
LOG_FILE = "battery_log.txt"
INTERVAL = 60  # seconds between readings


def get_battery_info():
    """Get current battery information."""
    battery = psutil.sensors_battery()
    
    if battery is None:
        return None
    
    info = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "percent": battery.percent,
        "plugged": battery.power_plugged,
        "time_left": battery.secsleft if battery.secsleft > 0 else None,
    }
    return info


def format_time(seconds):
    """Convert seconds to human-readable format."""
    if seconds is None or seconds < 0:
        return "N/A"
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    return f"{hours}h {minutes}m"


def log_battery():
    """Log battery info to file."""
    info = get_battery_info()
    
    if info is None:
        print("No battery detected — this appears to be a desktop system.")
        return
    
    status = "Charging" if info["plugged"] else "Discharging"
    time_left = format_time(info["time_left"])
    
    # Create log entry
    log_entry = (
        f"[{info['timestamp']}] "
        f"Battery: {info['percent']:.0f}% | "
        f"Status: {status} | "
        f"Time remaining: {time_left}\n"
    )
    
    # Append to file
    with open(LOG_FILE, "a") as f:
        f.write(log_entry)
    
    print(log_entry.strip())


def monitor_continuous():
    """Monitor battery continuously and log to file."""
    print(f"Battery Monitor Started")
    print(f"Logging to: {os.path.abspath(LOG_FILE)}")
    print(f"Interval: {INTERVAL} seconds")
    print(f"Press Ctrl+C to stop\n")
    
    try:
        while True:
            log_battery()
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped.")


def show_current():
    """Show current battery status without logging."""
    info = get_battery_info()
    
    if info is None:
        print("No battery detected.")
        return
    
    status = "Charging" if info["plugged"] else "On Battery"
    time_left = format_time(info["time_left"])
    
    print("=" * 50)
    print("BATTERY STATUS")
    print("=" * 50)
    print(f"Level:          {info['percent']:.0f}%")
    print(f"Status:         {status}")
    print(f"Time remaining: {time_left}")
    print("=" * 50)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--current":
        # Just show current status
        show_current()
    else:
        # Start continuous monitoring
        monitor_continuous()
