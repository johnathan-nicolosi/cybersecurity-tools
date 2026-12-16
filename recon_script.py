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

# Function to run amass for subdomain enumeration
def run_amass(ip):
        print("Running amass for subdomain enumeration...")
        try:
                amass_cmd = f'amass enum -d {ip}'
                amass_output = subprocess.check_output(amass_cmd, shell=True, text=True)
                print(amass_output)
        except Exception as e:
                print(f"An error occured while running amass: {e}")

if __name__ == "__main__":
        ip_address = input("Enter the IP address to scan: ")
        #ip_address = "192.168.1.1"

        run_nmap_scan(ip_address)
        run_dirb(ip_address)
        run_amass(ip_address)
