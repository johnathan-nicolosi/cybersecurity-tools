import os
import subprocess

# Function to run Nmap scan on all ports
def run_nmap_scan(ip):
        print("Running Nmap scan on all ports...")
        try:
                nmap_cmd = f'nmap -p- T4 {ip}'
                nmap_output = subprocess.check_output(nmap_cmd, shell=True, text=True)
                print(nmap_output)
        except Exception as e:
                print(f"An error occured while running Nmap: {e}")

# Function to run dirb for directory enumeration
def run_dirb(ip):
        print("Running dirb for directory enumeration...")
        try:
                dirb_cmd = f'dirb http://{ip}'
                dirb_output = subprocess.check_output(dirb_cmd, shell=True, text=True)
                print(dirb_output)
        except Exception as e:
                print(f"An error occured while running dirb: {e}")

# Function to run whatweb to identify web technologies
def run_whatweb(ip):
    print("Running whatweb to identify web technologies...")
    try:
        whatweb_cmd = f'whatweb http://{ip}'
        whatweb_output = subprocess.check_output(whatweb_cmd, shell=True, text=True)
        print(whatweb_output)
    except Exception as e:
        print(f"An error occurred while running whatweb: {e}")

if __name__ == "__main__":
        ip_address = input("Enter the IP address to scan: ")
        #ip_address = "127.0.0.1"

        run_nmap_scan(ip_address)
        run_dirb(ip_address)
        run_whatweb(ip_address)
