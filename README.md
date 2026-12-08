# Port Scanner and Banner Grabber

A multithreaded TCP port scanner written in Python. It finds open ports on a target and grabs service banners.

## Features
- Scans a range of TCP ports
- Grabs banners from open ports
- Multithreaded for speed
- Saves results to a file

## Usage
python scanner.py 127.0.0.1 -s 1 -e 9000 -o results.txt

## Example output
![Scan output](Screenshot2.png)

## What I learned
- How sockets and the TCP handshake work
- Using threads to speed up network tasks
- Building a command-line tool with argparse

## Legal and ethical use
Only scan systems you own or have written permission to test. Unauthorized scanning may be illegal.