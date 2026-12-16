import subprocess

def discover_devices(network_cidr):
    # -a: show only alive
    # -q: quiet mode
    # -g: generate IP range from CIDR
    # -r1: retry once
    # -t500: 500ms timeout
    result = subprocess.run(
        ["fping", "-a", "-q", "-g", "-r1", "-t500", network_cidr],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True
    )
    return result.stdout.strip().split("\n") if result.stdout else []

if __name__ == "__main__":
    network_cidr = "192.168.1.0/24"
    print("Discovering devices on the network with fping...")
    devices = discover_devices(network_cidr)
    print("Devices found:")
    for device in devices:
        print(device)
