# 🔍 Port Status Checker

A clean, beginner-friendly Python terminal application that checks whether a TCP port (or a small range of up to 100 ports) is **OPEN** or **CLOSED** on an authorized host using Python's built-in `socket` module.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Networking](https://img.shields.io/badge/Networking-TCP%20Sockets-2EA44F?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-blue?style=for-the-badge)
![GitHub Profile](https://img.shields.io/badge/GitHub-%40dinesh37518-181717?style=for-the-badge&logo=github)

> **Developer:** [@dinesh37518](https://github.com/dinesh37518)

---

## ⚠️ Permission & Ethical-Use Disclaimer

> "This tool is intended only for systems you own or have explicit permission to test. You may use 127.0.0.1, localhost, or the Nmap-authorized scanme.nmap.org practice host. Unauthorized port scanning is prohibited."

Scanning networks or servers without permission may violate laws, terms of service, or network policies. This tool intentionally enforces conservative safety limits (maximum **100 ports** per run, **1-second timeout**, and sequential single-threaded checks with no aggressive scanning features).

---

## 📖 Introduction

When learning computer networking, one of the most useful foundational concepts is understanding how **TCP ports** work. Services such as web servers, SSH servers, and databases listen on numbered TCP ports to accept incoming connections.

**Port Status Checker** demonstrates this concept clearly in Python: it creates a TCP socket for each requested port, attempts a safe connection check with `connect_ex()`, closes the socket automatically using a context manager, and displays whether the port is `OPEN` or `CLOSED`.

---

## ✨ Features

- ✅ Uses only Python's built-in `socket` module (zero external dependencies)
- 🎯 Supports checking a **single port** (e.g., `8000`) or a **small range** (e.g., `20-25`)
- 🔢 Validates TCP port numbers strictly between **1 and 65535**
- 🛡️ Caps port ranges to a maximum of **100 ports** per scan
- ⏱️ Applies a **1-second socket timeout** per port check
- 🧹 Always closes sockets reliably with Python's `with` context manager
- 🌐 Resolves hostnames cleanly and handles DNS / invalid hostname errors without tracebacks
- 🔒 Prompts for explicit permission confirmation before scanning hosts outside the default practice list (`127.0.0.1`, `localhost`, `scanme.nmap.org`)
- 🖥️ Clean, readable terminal output using uppercase `OPEN` and `CLOSED` labels
- 🧪 Includes a unit and CLI test suite built with Python's `unittest` module

---

## 🛠️ Technologies Used

| Technology | Purpose |
| --- | --- |
| **Python 3.9+** | Core programming language |
| **`socket` (Standard Library)** | IPv4 TCP socket creation, DNS resolution, and `connect_ex()` port checks |
| **`unittest` / `unittest.mock` (Standard Library)** | Automated unit and workflow testing |
| **CLI / Terminal** | Clean interactive user interface |

---

## 📂 Project Structure

```text
port-status-checker/
├── port_checker.py
├── README.md
├── requirements.txt
├── .gitignore
└── tests/
    └── test_port_checker.py
```

---

## ⚙️ Installation Instructions

1. **Ensure Python 3.9+ is installed:**

   ```bash
   python --version
   ```

2. **Clone the repository** (update the URL if you use a different repository name):

   ```bash
   git clone https://github.com/dinesh37518/port-status-checker.git
   cd port-status-checker
   ```

3. **Dependencies:**

   No external packages are required! `requirements.txt` documents that only Python's built-in standard library is used, so you can run the project immediately without installing anything via `pip`.

---

## 🚀 How to Run the Script

From inside the `port-status-checker/` directory, run:

```bash
python port_checker.py
```

Follow the prompts:
1. Enter a host (for example: `127.0.0.1`, `localhost`, or `scanme.nmap.org`).
2. Enter a single port (for example: `8000`) or a small range (for example: `20-25`).

> **Note:** On macOS or Linux, you may need to use `python3` instead of `python`.

---

## 💡 Usage Examples & Sample Terminal Output

### Single-Port Checking Example (`8000`)

```text
================================================
              PORT STATUS CHECKER
================================================
Check whether TCP ports are OPEN or CLOSED on a
specified host using Python's socket module.

Authorized practice hosts: 127.0.0.1, localhost,
and scanme.nmap.org. Scanning other systems
requires explicit permission.
Safety limits: max 100 ports | 1s timeout
================================================

Enter host (e.g., 127.0.0.1): 127.0.0.1
Enter port or range (e.g., 8000 or 20-25): 8000

Host: 127.0.0.1
Ports: 8000

Scanning...

Port 8000 : OPEN

Scan completed.
```

### Port-Range Checking Example (`20-25`)

```text
Enter host (e.g., 127.0.0.1): 127.0.0.1
Enter port or range (e.g., 8000 or 20-25): 20-25

Host: 127.0.0.1
Ports: 20-25

Scanning...

Port 20 : CLOSED
Port 21 : CLOSED
Port 22 : CLOSED
Port 23 : CLOSED
Port 24 : CLOSED
Port 25 : CLOSED

Scan completed.
Summary: 0 OPEN, 6 CLOSED (6 total)
```

---

## 🧪 Local HTTP Server Testing Guide

Follow these steps to verify every behavior safely on your own computer:

### Open vs. Closed Check (Port `8000`)

1. **Open Terminal 1** and start Python's built-in local HTTP server on port `8000`:

   ```bash
   python -m http.server 8000
   ```

2. **Open Terminal 2** and run the Port Status Checker:

   ```bash
   python port_checker.py
   ```

   Enter:
   - Host: `127.0.0.1`
   - Port: `8000`

3. Confirm the output displays:

   ```text
   Port 8000 : OPEN
   ```

4. Go back to **Terminal 1** and stop the web server by pressing `Ctrl+C`.

5. Run `python port_checker.py` again in **Terminal 2** with:
   - Host: `127.0.0.1`
   - Port: `8000`

   Confirm the output now displays:

   ```text
   Port 8000 : CLOSED
   ```

### Additional Verification Cases

| # | Test Case | Example Input | Expected Result |
| --- | --- | --- | --- |
| 6 | Unresolvable hostname | Host: `nonexistent-host.invalid` | Clear `Error: Could not resolve hostname ...` message (no Python traceback) |
| 7 | Invalid port input | Host: `127.0.0.1`, Port: `abc` or `70000` or `0` | Clear validation error message explaining ports must be `1`–`65535` |
| 8 | Invalid port range | Host: `127.0.0.1`, Port: `25-20` or `20-` or `20-25-30` | Clear error message showing the expected `start-end` format |
| 9 | Range over 100 ports | Host: `127.0.0.1`, Port: `1-101` | Clear error message stating the maximum limit is `100` ports |
| 10 | Valid small range | Host: `127.0.0.1`, Port: `20-25` | Prints `OPEN` or `CLOSED` for each port from `20` through `25`, plus a summary line |

### Running the Automated Test Suite

You can also run the automated `unittest` suite from the `port-status-checker/` directory:

```bash
python -m unittest discover -s tests -v
```

---

## 📊 Expected Open and Closed Behavior

- **`OPEN`** — `connect_ex((host, port))` returned `0`. A service is actively listening and accepting TCP connections on that port.
- **`CLOSED`** — `connect_ex((host, port))` returned a non-zero error code (for example, connection refused or timed out after `1` second). Either no service is listening on that port, or a firewall is blocking/dropping the connection attempt.

> Because firewalls can silently drop packets, a `CLOSED` result in a simple `connect_ex()` check means a TCP connection could not be completed within the 1-second timeout.

---

## 🌐 Common TCP Ports Explained

| Port | Common Use |
| --- | --- |
| `22` | SSH - Secure remote login |
| `80` | HTTP - Standard web traffic |
| `443` | HTTPS - Secure encrypted web traffic |

---

## 🛡️ Error Handling

The script gracefully handles invalid input and runtime errors without printing raw Python tracebacks:

- **Empty or malformed hosts** (empty input, URLs containing `http://` / `https://`, or spaces)
- **DNS resolution failures** (`socket.gaierror` and `UnicodeError`) with a clear hostname error message
- **Invalid ports** (non-numeric text, decimals, negative numbers, `0`, or numbers above `65535`)
- **Invalid ranges** (reversed ranges like `25-20`, missing endpoints like `20-`, or extra hyphens like `20-25-30`)
- **Oversized ranges** (more than `100` ports in a single request)
- **Socket errors and timeouts** (caught cleanly and reported as `CLOSED` while ensuring the socket is closed via context manager)
- **User cancellation** (`Ctrl+C` / `KeyboardInterrupt` and `EOFError`)

---

## 🔮 Future Enhancements

- Add optional command-line arguments using `argparse` (for non-interactive use)
- Display common service names next to well-known ports (such as `SSH`, `HTTP`, `HTTPS`)
- Add optional IPv6 support alongside IPv4
- Export authorized scan results to a plain-text or CSV report file
- Display total elapsed scan time for each run

---

## 👤 Author

**Dinesh**
- GitHub: [@dinesh37518](https://github.com/dinesh37518)
- Profile URL: https://github.com/dinesh37518
