import socket

def scan(host: str, ports=range(20, 1025)):
    print(f"Scanning {host}...")
    for p in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.2)
            if s.connect_ex((host, p)) == 0:
                print(f"[OPEN] {p}")

if __name__ == "__main__":
    # Example: scans localhost on ports 20-100
    scan("127.0.0.1", range(20, 100))
