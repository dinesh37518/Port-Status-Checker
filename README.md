<div align="center">

# 🔍 Port Status Checker

**A clean, beginner-friendly Python CLI tool for safely checking TCP port status on authorized hosts.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![TCP Networking](https://img.shields.io/badge/TCP-Networking-0A7E8C?style=for-the-badge)](https://docs.python.org/3/library/socket.html)
[![Standard Library](https://img.shields.io/badge/Dependencies-Standard%20Library-2EA44F?style=for-the-badge)](requirements.txt)
[![Educational Project](https://img.shields.io/badge/Purpose-Educational%20Project-6F42C1?style=for-the-badge)](#-ethical-use-and-permission)
[![GitHub Profile](https://img.shields.io/badge/GitHub-%40dinesh37518-181717?style=for-the-badge&logo=github)](https://github.com/dinesh37518)

<p>
  <a href="#-introduction">Introduction</a> •
  <a href="#-features">Features</a> •
  <a href="#-project-structure">Structure</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-usage-examples">Usage</a> •
  <a href="#-local-testing-guide">Testing</a> •
  <a href="#-how-it-works">How It Works</a> •
  <a href="#-ethical-use-and-permission">Ethical Use</a>
</p>

</div>

---

> [!WARNING]
> **Ethical Use & Permission Notice**
>
> "This tool is intended only for systems you own or have explicit permission to test. You may use 127.0.0.1, localhost, or the Nmap-authorized scanme.nmap.org practice host. Unauthorized port scanning is prohibited."

---

## 📖 Introduction

**Port Status Checker** is a lightweight, beginner-friendly Python command-line utility built to demonstrate the fundamentals of TCP networking. Using Python's built-in `socket` module, it checks whether a single TCP port or a small range of ports on a target host is **`OPEN`** or **`CLOSED`**.

Designed with clarity, safety, and readability in mind, the script validates every user input, caps port ranges to **100 ports maximum**, uses a **1-second timeout**, closes every socket reliably via a context manager, and explains errors clearly instead of crashing with raw Python tracebacks.

---

## ✨ Features

| Feature | Details |
| --- | --- |
| 🔌 **TCP Port Checking** | Creates an IPv4 TCP socket (`AF_INET`, `SOCK_STREAM`) for each port check using `connect_ex()` |
| 🎯 **Single-Port Checking** | Quickly test an individual port such as `8000` |
| 📏 **Small Port-Range Checking** | Check consecutive port ranges such as `20-25` (whitespace around `-` is accepted) |
| 📢 **Clear Status Reporting** | Displays uppercase `OPEN` and `CLOSED` results with a summary line for multi-port checks |
| ⏱️ **One-Second Socket Timeout** | Applies a `1.0`-second timeout to avoid hanging on unresponsive ports |
| 🌐 **Hostname Resolution Handling** | Resolves DNS once up front and reports `socket.gaierror` / `UnicodeError` cleanly |
| ✅ **Strict Input Validation** | Rejects empty hosts, URL schemes (`http://` / `https://`), spaces, non-numeric ports, reversed/malformed ranges, and ports outside `1`–`65535` |
| 🛡️ **100-Port Range Limit** | Restricts scans to a maximum of `100` ports per run for safe, educational usage |
| 📦 **No External Dependencies** | Runs purely on Python's built-in standard library (zero `pip` installs required) |
| 🔒 **Authorized-Host Prompt** | Asks for explicit confirmation (`y/N`) before scanning hosts outside `127.0.0.1`, `localhost`, and `scanme.nmap.org` |
| 🧹 **Reliable Cleanup & Interrupts** | Uses a `with` context manager to close sockets and handles `Ctrl+C` (`KeyboardInterrupt`) gracefully |

---

## 🛠️ Tech Stack

| Layer | Technology | Role |
| --- | --- | --- |
| Language | **Python 3 (3.9+)** | Core script and CLI workflow |
| Networking Library | **`socket` module** | IPv4 TCP sockets, DNS resolution, and `connect_ex()` checks |
| Protocol | **TCP Networking** | Connection-oriented port reachability checks |
| Testing | **`unittest` / `unittest.mock`** | Standard-library unit and CLI workflow tests |

---

## 📂 Project Structure

```text
Port-Status-Checker/
├── port_checker.py
├── README.md
├── requirements.txt
├── .gitignore
└── tests/
    └── test_port_checker.py
```

| File | Description |
| --- | --- |
| [`port_checker.py`](port_checker.py) | Main interactive CLI script implementing host validation, DNS lookup, port/range parsing, and safe TCP port checks |
| [`README.md`](README.md) | Project documentation, usage examples, testing guide, and ethical-use notice |
| [`requirements.txt`](requirements.txt) | Notes that only Python's standard library is required (no external packages) |
| [`.gitignore`](.gitignore) | Standard Python ignore rules for cache files, virtual environments, editors, and OS clutter |
| [`tests/test_port_checker.py`](tests/test_port_checker.py) | Automated test suite covering validation, DNS errors, socket handling, safety limits, and CLI output |

---

## ⚙️ Installation

1. **Verify Python 3.9+ is installed:**

   ```bash
   python --version
   ```

2. **Clone the repository and move into the project directory:**

   ```bash
   git clone https://github.com/dinesh37518/Port-Status-Checker.git
   cd Port-Status-Checker
   ```

3. **No third-party installation needed:**

   Because this project uses only Python's built-in standard library, there are no external packages to install. (`requirements.txt` is included solely to document this clearly.)

---

## ▶️ Execution

Run the script from the root of the repository:

```bash
python port_checker.py
```

> **Tip:** On macOS or Linux systems where `python` is not aliased to Python 3, run `python3 port_checker.py`.

To run the included automated test suite:

```bash
python -m unittest discover -s tests -v
```

---

## 💡 Usage Examples

When prompted by `port_checker.py`, enter an authorized **host** and either a **single port** or a **small port range** (up to `100` ports).

| Scenario | Host Input | Port / Range Input | Notes |
| --- | --- | --- | --- |
| Single local port | `127.0.0.1` | `8000` | Ideal for testing with `python -m http.server 8000` |
| Loopback hostname | `localhost` | `8000` | Tests local hostname resolution and loopback connection |
| Small port range | `127.0.0.1` | `20-25` | Checks ports `20`, `21`, `22`, `23`, `24`, and `25` sequentially |
| Authorized practice host | `scanme.nmap.org` | `80` | Nmap's official host explicitly intended for authorized testing |

> **Note:** If you enter a resolvable host other than `127.0.0.1`, `localhost`, or `scanme.nmap.org`, the script will display a permission notice and ask you to confirm (`y/N`) before scanning.

---

## 🖥️ Sample Output

> **Note:** The outputs below are **illustrative examples**. Actual `OPEN` and `CLOSED` results depend on the target host, running services, firewall rules, and network conditions.

### Open Single Port (`127.0.0.1`, Port `8000`)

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

### Closed Single Port (`127.0.0.1`, Port `8000`)

```text
Host: 127.0.0.1
Ports: 8000

Scanning...

Port 8000 : CLOSED

Scan completed.
```

### Small Port Range (`127.0.0.1`, Ports `20-25`)

```text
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

## 🧪 Local Testing Guide

Verify the script safely on your own machine using Python's built-in HTTP server:

### Step 1: Start a local web server

In **Terminal 1**, run:

```bash
python -m http.server 8000
```

### Step 2: Check port `8000` while the server is running

In **Terminal 2**, run `python port_checker.py` with:
- Host: `127.0.0.1`
- Port: `8000`

Expected output while the server is running:

```text
Port 8000 : OPEN
```

### Step 3: Stop the HTTP server

Return to **Terminal 1** and press **`Ctrl+C`** to shut down the server.

### Step 4: Check port `8000` again

Run `python port_checker.py` again in **Terminal 2** with host `127.0.0.1` and port `8000`.

Expected output after stopping the server:

```text
Port 8000 : CLOSED
```

> **Heads-up:** If another application or local service is already listening on port `8000`, the port may still report `OPEN` even after stopping Python's HTTP server.

### Quick Error-Handling Checks

| Test Case | Example Input | Expected Behavior |
| --- | --- | --- |
| Unresolvable hostname | `nonexistent-host.invalid` | Prints `Error: Could not resolve hostname ...` (no traceback) |
| Invalid single port | `abc`, `0`, or `70000` | Prints a clear error stating ports must be between `1` and `65535` |
| Invalid port range | `25-20`, `20-`, or `20-25-30` | Prints a clear format/order error message |
| Oversized range | `1-101` | Prints an error stating the maximum limit is `100` ports |

---

## 🌐 Common TCP Ports

| Port | Protocol / Service | Common Purpose |
| :---: | --- | --- |
| `22` | **SSH** | Secure remote login |
| `80` | **HTTP** | Standard web traffic |
| `443` | **HTTPS** | Encrypted web traffic using TLS |

---

## 🔄 How It Works

```mermaid
flowchart LR
    A["Enter Host"] --> B["Validate & Resolve DNS"]
    B --> C["Confirm Authorized Host"]
    C --> D["Enter Port or Range"]
    D --> E["Validate 1-65535 & Max 100"]
    E --> F["Create TCP Socket (1s Timeout)"]
    F --> G["Call connect_ex((host, port))"]
    G --> H{"Result == 0?"}
    H -->|Yes| I["Print OPEN"]
    H -->|No| J["Print CLOSED"]
```

1. **User enters a host** — leading/trailing whitespace is trimmed, empty strings, URL schemes (`http://` / `https://`), and spaces are rejected, and `socket.gethostbyname()` resolves the hostname to an IPv4 address once before scanning.
2. **User enters a port or range** — single ports and `start-end` ranges are validated to be whole numbers from `1` to `65535` and capped at `100` ports per run.
3. **Python creates a TCP socket** — each check creates an IPv4 TCP socket (`socket.AF_INET`, `socket.SOCK_STREAM`) inside a `with` context manager so the socket is always closed.
4. **Socket timeout is set to one second** — `sock.settimeout(1.0)` prevents indefinite waiting on unresponsive hosts.
5. **`connect_ex((host, port))` attempts the connection** — returns a status code instead of raising an exception for refused connections.
6. **Return value `0` means `OPEN`** — the TCP handshake succeeded and a service accepted the connection.
7. **Any other return value is displayed as `CLOSED`** — following the project's simplified educational reporting rule.
8. **Invalid hostnames and input errors are handled gracefully** — DNS failures (`socket.gaierror`, `UnicodeError`), validation errors (`ValueError`), generic socket errors (`OSError`), and `Ctrl+C` (`KeyboardInterrupt` / `EOFError`) all exit cleanly with readable messages.

---

## ⚠️ Limitations

- **A failed connection does not always mean a service is absent:** Firewalls, packet filters, strict timeouts, rate limits, and network routing issues can block or drop TCP connection attempts, causing a filtered port to appear `CLOSED`.
- **IPv4 only:** Uses `socket.AF_INET` and `socket.gethostbyname()`, so IPv6-only targets are not currently supported.
- **Sequential checks:** Ports are checked one at a time by design to keep behavior gentle, predictable, and easy for beginners to read.
- **Basic reachability check only:** Reports only `OPEN` or `CLOSED` status — it does **not** perform OS fingerprinting, banner grabbing, or vulnerability scanning.

---

## 🛡️ Ethical Use and Permission

> "This tool is intended only for systems you own or have explicit permission to test. You may use 127.0.0.1, localhost, or the Nmap-authorized scanme.nmap.org practice host. Unauthorized port scanning is prohibited."

- **Educational purpose only:** This script is a beginner Python networking assignment, **not** an advanced vulnerability scanner or penetration-testing framework.
- **Respect network rules:** Always obtain explicit written authorization before checking any external host, corporate network, school network, or cloud system you do not own.
- **Built-in guardrails:** Conservative `100`-port cap, `1.0`-second timeout, sequential execution, and explicit confirmation prompts for non-default hosts.

---

## 🚀 Future Improvements

- 🎨 Colored terminal output for quicker scanning of `OPEN` vs. `CLOSED` results
- ⚡ Optional command-line arguments (e.g., via `argparse`) for non-interactive runs
- 📄 CSV report export for saving authorized scan summaries
- 🧪 Expanded automated unit tests and GitHub Actions CI workflows (building on [`tests/test_port_checker.py`](tests/test_port_checker.py))
- ⏲️ Scan duration display showing total elapsed time

---

## 👤 Author

<div align="center">

<a href="https://github.com/dinesh37518">
  <img src="https://github.com/dinesh37518.png" width="96" alt="Dinesh GitHub Avatar" />
</a>

### **Dinesh**

GitHub: **[@dinesh37518](https://github.com/dinesh37518)** • Profile: https://github.com/dinesh37518

*Built as a beginner-friendly Python networking project.*

</div>
