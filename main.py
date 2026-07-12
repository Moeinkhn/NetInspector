import requests
import socket
import subprocess
import time
import os


VERSION = "0.0.3"
AUTHOR = "ByteForge"

# ==========================
# Feature 1 - Internet Status
# ==========================
def internet_status():
    try:
        requests.get("https://www.google.com", timeout=3)
        print("🟢 Internet: Online")

    except requests.RequestException:
        print("🔴 Internet: Offline")


# ==========================
# Feature 2 - Public IP
# ==========================
def public_ip():
    response = requests.get("https://api.ipify.org")
    ip = response.text

    print()
    print("==============================")
    print("Public IP :", ip)
    print("==============================")


# ==========================
# Feature 3 - Local IP
# ==========================
def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    s.connect(("8.8.8.8", 80))

    ip = s.getsockname()[0]

    s.close()

    print()
    print("==============================")
    print("Local IP :", ip)
    print("==============================")


# ==========================
# Feature 4 - DNS Lookup
# ==========================
def dns_lookup():
    domain = input("Enter Domain: ")

    ip = socket.gethostbyname(domain)

    print()
    print("==============================")
    print("Domain :", domain)
    print("IP     :", ip)
    print("==============================")

# ==========================
# Feature 6 - Reverse DNS Lookup
# ==========================
def reverse_dns():

    ip = input("Enter IP Address: ")

    try:
        domain = socket.gethostbyaddr(ip)

        print()
        print("==============================")
        print("IP     :", ip)
        print("Domain :", domain[0])
        print("==============================")

    except socket.herror:
        print()
        print("==============================")
        print("No Domain Found")
        print("==============================")

# ==========================
# Feature 5 - Ping Host
# ==========================
def ping_host():
    host = input("Enter Host or IP: ")

    print()

    subprocess.run(["ping", host])

def splash_screen():

    os.system("cls")

    print("╔══════════════════════════════════════════════╗")
    print("║                                              ║")
    print("║          🚀 Starting NetInspector            ║")
    print("║                                              ║")
    print("╚══════════════════════════════════════════════╝")
    print()

    modules = [
        "Loading Network Engine...",
        "Loading Scanner Module...",
        "Loading DNS Module...",
        "Loading HTTP Module...",
        "Loading Utilities..."
    ]

    for module in modules:
        print(f"✓ {module}")
        time.sleep(0.35)

    print("\nInitializing...\n")

    bar = ""

    for i in range(20):
        bar += "█"
        print(f"\r[{bar:<20}] {5*(i+1)}%", end="")
        time.sleep(0.06)

    print("\n\nWelcome to NetInspector 😈")
    time.sleep(1)

    os.system("cls")

# ==========================
# Banner
# ==========================
def banner():
    print(r"""
███╗   ██╗███████╗████████╗██╗███╗   ██╗███████╗██████╗ ███████╗ ██████╗████████╗ ██████╗ ██████╗
████╗  ██║██╔════╝╚══██╔══╝██║████╗  ██║██╔════╝██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗
██╔██╗ ██║█████╗     ██║   ██║██╔██╗ ██║███████╗██████╔╝█████╗  ██║        ██║   ██║   ██║██████╔╝
██║╚██╗██║██╔══╝     ██║   ██║██║╚██╗██║╚════██║██╔═══╝ ██╔══╝  ██║        ██║   ██║   ██║██╔══██╗
██║ ╚████║███████╗   ██║   ██║██║ ╚████║███████║██║     ███████╗╚██████╗   ██║   ╚██████╔╝██║  ██║
╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝     ╚══════╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝

                    🌐 Network Analysis Toolkit
                         Version {version}           by {byte forge(MOEIN)}
══════════════════════════════════════════════════════════════════════════════════════════════════════
""")
# ==========================
# Feature 7 - Traceroute
# ==========================
def traceroute():

    host = input("Enter Host or IP: ")

    print()

    subprocess.run(["tracert", host])

# ==========================
# Feature 8 - Port Scanner
# ==========================

def port_scanner():

    host = input("Enter Host or IP: ")

    start_port = int(input("Start Port: "))
    end_port = int(input("End Port: "))

    print()
    print("Scanning...\n")

    for port in range(start_port, end_port + 1):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(0.5)

        result = s.connect_ex((host, port))

        if result == 0:
            print(f"✅ Port {port} OPEN")

        s.close()

    print("\nScan Completed ✅")

# ==========================
# Feature 9 - HTTP Header Scanner
# ==========================

def http_headers():

    url = input("Enter Website (example: https://google.com): ")

    try:

        response = requests.get(url, timeout=5)

        print()

        print("==============================")

        for key, value in response.headers.items():

            print(f"{key}: {value}")

        print("==============================")

    except requests.RequestException:

        print("❌ Failed to connect.")

# ==========================
# Main Menu
# ==========================
def menu():
    banner()

    print("🌐  1 │ Internet Status")
    print("🌍  2 │ Public IP")
    print("🏠  3 │ Local IP")
    print("🔎  4 │ DNS Lookup")
    print("📡  5 │ Ping Host")
    print("🔁  6 │ Reverse DNS")
    print("🛣️  7 │ Traceroute")
    print("🚪  8 │ Port Scanner")
    print("📄  9 │ HTTP Headers")
    print("❌  0 │ Exit")
    print("────────────────────────────────────────────")

    choice = input("➜ Select Option : ")

    if choice == "1":
        internet_status()

    elif choice == "2":
        public_ip()

    elif choice == "3":
        local_ip()

    elif choice == "4":
        dns_lookup()

    elif choice == "5":
        ping_host()

    elif choice == "6":
        reverse_dns()

    elif choice == "7":
        traceroute()

    elif choice == "8":
        port_scanner()

    elif choice == "9":
        http_headers()

    elif choice == "0":
        print("\nGoodbye 👋")
        exit()

    else:
        print("\n❌ Invalid Option")


# ==========================
# Program Loop
# ==========================
splash_screen()

while True:
    menu()

    input("\nPress Enter to return to menu...")

    print("\n" * 3)