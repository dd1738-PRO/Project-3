"""
Name: Donyea Smith
Date: 14 April 2026
Description: A modular system health monitoring tool that checks CPU, 
memory, and network metrics, handles errors, and logs results.
"""

import cpu_monitor
import memory_monitor
import network_monitor
from exceptions import (
    ServiceUnavailableError,
    DataCorruptionError,
    ConnectionTimeoutError,
    ThresholdExceededError
)

CPU_THRESHOLD = 80.0
MEMORY_THRESHOLD = 75.0
NETWORK_THRESHOLD = 90.0

def check_cpu():
    try:
        data = cpu_monitor.get_cpu_metrics()
        if data['usage_percent'] > CPU_THRESHOLD:
            raise ThresholdExceededError("CPU usage exceeds threshold")
        return {"status": "Healthy", "data": data}
    except ServiceUnavailableError:
        return {"status": "Error", "data": "Service Unavailable"}
    except ThresholdExceededError as e:
        return {"status": "Warning", "data": str(e)}

def check_memory():
    try:
        data = memory_monitor.get_memory_metrics()
        if data['usage_percent'] > MEMORY_THRESHOLD:
            raise ThresholdExceededError("Memory usage exceeds threshold")
        return {"status": "Healthy", "data": data}
    except DataCorruptionError:
        return {"status": "Error", "data": "Data Corrupted"}
    except ThresholdExceededError as e:
        return {"status": "Warning", "data": str(e)}

def check_network():
    try:
        data = network_monitor.get_network_metrics()
        if data['usage_percent'] > NETWORK_THRESHOLD:
            raise ThresholdExceededError("Network usage exceeds threshold")
        return {"status": "Healthy", "data": data}
    except ConnectionTimeoutError:
        return {"status": "Error", "data": "Connection Timed Out"}
    except ThresholdExceededError as e:
        return {"status": "Warning", "data": str(e)}

def run_checks():
    return {
        "cpu": check_cpu(),
        "memory": check_memory(),
        "network": check_network()
    }

def log_results(results, filepath):
    try:
        with open(filepath, 'a') as log_file:
            log_file.write(f"Results: {results}\n")
    except Exception as e:
        print(f"Logging failed: {e}")
    finally:
        print("Logging operation complete.")

def generate_report(results):
    report = "--- System Health Report ---\n"
    for service, info in results.items():
        report += f"{service.upper()}: {info['status']} - {info['data']}\n"
    return report

def main():
    results = run_checks()
    report = generate_report(results)
    print(report)
    log_results(results, "monitor.log")

if __name__ == "__main__":
    main()