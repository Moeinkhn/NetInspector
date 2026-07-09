import requests
import socket
import subprocess

VERSION = "0.0.1"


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
# Feature 5 - Ping Host
# ==========================
def ping_host():
    host = input("Enter Host or IP: ")

    print()

    subprocess.run(["ping", host])


# ==========================
# Banner
# ==========================
def banner():
    print("===================================")
    print(f"      NetInspector v{VERSION}")
    print("===================================")


# ==========================
# Main Menu
# ==========================
def menu():
    banner()

    print("1. Internet Status")
    print("2. Public IP")
    print("3. Local IP")
    print("4. DNS Lookup")
    print("5. Ping Host")
    print("0. Exit")

    choice = input("\nSelect Option: ")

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

    elif choice == "0":
        print("\nGoodbye 👋")
        exit()

    else:
        print("\n❌ Invalid Option")


# ==========================
# Program Loop
# ==========================
while True:
    menu()

    input("\nPress Enter to return to menu...")

    print("\n" * 3)