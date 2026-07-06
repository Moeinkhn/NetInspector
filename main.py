import requests
import socket
#شروع
def internet_status():# قابلیت 1
    try:
        requests.get("https://www.google.com", timeout=3)
        print("🟢 Internet: Online")

    except:
         print("🔴 Internet: Offline")

def dns_lookup():
    domain = input("Enter Domain: ")#گرفتن اسم دامنه از کاربر

    ip = socket.gethostbyname(domain)

    print()
    print("==============================")
    print("Domain :", domain)
    print("IP :", ip)
    print("==============================")

def public_ip():
    response = requests.get("https://api.ipify.org")
    ip = response.text

    print()
    print("==============================")
    print("Public IP :", ip)
    print("==============================")
#پایان

#شروع
def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    s.connect(("8.8.8.8", 80))

    ip = s.getsockname()[0]

    s.close()

    print()
    print("==============================")
    print("Local IP :", ip)
    print("==============================")
# تمام

def menu():
    print("===================================")
    print("         NetInspector")
    print("===================================")
    print("1. Internet Status")
    print("2. Public IP")
    print("3. Local IP")
    print("4. DNS Lookup ")
    print("0. Exit")

    choice = input("Select Option: ")

    if choice == "1":
        internet_status()

    elif choice == "2":
        public_ip()

    elif choice == "3":
        local_ip() 
    
    elif choice == "4":
        dns_lookup()

    elif choice == "0":
        print("Goodbye!")

    else:
        print("Invalid Option")


menu()