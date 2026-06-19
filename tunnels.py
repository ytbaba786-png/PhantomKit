import subprocess
import threading
import time

def start_cloudflare():
    subprocess.Popen(["cloudflared", "tunnel", "--url", "http://localhost:8080"])

def start_ngrok():
    subprocess.Popen(["ngrok", "http", "8080"])

def start_serveo():
    subprocess.Popen(["ssh", "-R", "80:localhost:8080", "serveo.net"])

def start_local():
    print("🌐 Local: http://localhost:8080")

if __name__ == "__main__":
    print("[TUNNEL] Choose: cloudflare / ngrok / serveo / local")
    choice = input("> ").strip()
    if choice == "cloudflare": start_cloudflare()
    elif choice == "ngrok": start_ngrok()
    elif choice == "serveo": start_serveo()
    else: start_local()
    while True: time.sleep(1)