import argparse
import socket
from concurrent.futures import ThreadPoolExecutor
import re

def scan_port(host, port, timeout=1):
    """Return True if the TCP port is open."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0


def grab_banner(host, port, timeout=2):
    """Try to read the service banner from an open port."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((host, port))
            if port in (80, 8000, 8080):
                s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                        
            data = s.recv(1024).decode(errors="ignore")
            # keep only readable text runs, on one line
            return " ".join(re.findall(r"[ -~]{3,}", data))[:100]
    except Exception:
        return ""


def scan_fast(host, start, end, workers=100):
    """Scan a port range using threads."""
    results = []

    def check(port):
        if scan_port(host, port):
            banner = grab_banner(host, port)
            results.append((port, banner))
            print(f"[+] {port} open | {banner.splitlines()[0]if banner else ''}")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        pool.map(check, range(start, end + 1))
    return sorted(results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple TCP port scanner")
    parser.add_argument("host")
    parser.add_argument("-s", "--start", type=int, default=1)
    parser.add_argument("-e", "--end", type=int, default=1024)
    parser.add_argument("-o", "--output", help="save results to a file")
    args = parser.parse_args()

    results = scan_fast(args.host, args.start, args.end)

    if args.output:
        with open(args.output, "w") as f:
            for port, banner in results:
                f.write(f"{port}\t{banner}\n")