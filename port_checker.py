"""Port Status Checker.

A beginner-friendly command-line tool that checks whether a TCP port (or a
small range of up to 100 ports) is OPEN or CLOSED on an authorized host using
Python's built-in socket module.

Authorized practice hosts:
- 127.0.0.1 (your own computer)
- localhost (your own computer)
- scanme.nmap.org (Nmap's authorized testing host)

Only scan systems you own or have explicit permission to test.
"""

import socket

MIN_PORT = 1
MAX_PORT = 65535
MAX_RANGE_SIZE = 100
SOCKET_TIMEOUT = 1.0
AUTHORIZED_PRACTICE_HOSTS = {"127.0.0.1", "localhost", "scanme.nmap.org"}


def print_banner() -> None:
    """Display the terminal header and safe-usage reminder."""
    print("=" * 48)
    print("              PORT STATUS CHECKER")
    print("=" * 48)
    print("Check whether TCP ports are OPEN or CLOSED on a")
    print("specified host using Python's socket module.")
    print()
    print("Authorized practice hosts: 127.0.0.1, localhost,")
    print("and scanme.nmap.org. Scanning other systems")
    print("requires explicit permission.")
    print(f"Safety limits: max {MAX_RANGE_SIZE} ports | {SOCKET_TIMEOUT:g}s timeout")
    print("=" * 48)
    print()


def validate_host(host_input: str) -> str:
    """Validate basic host input formatting before DNS resolution."""
    host = host_input.strip()

    if not host:
        raise ValueError("Host cannot be empty. Please enter a hostname or IP address.")

    if "://" in host:
        raise ValueError(
            "Enter only the hostname or IP address without 'http://' or 'https://'."
        )

    if any(ch.isspace() for ch in host):
        raise ValueError("Hostname cannot contain spaces.")

    return host


def resolve_host(host: str) -> str:
    """Resolve a hostname or IPv4 address to an IPv4 address string.

    Raises:
        ValueError: If the hostname is invalid or cannot be resolved via DNS.
    """
    try:
        return socket.gethostbyname(host)
    except (socket.gaierror, UnicodeError) as exc:
        raise ValueError(
            f"Could not resolve hostname '{host}'. "
            "Please check the spelling and your network connection."
        ) from exc


def parse_single_port(text: str) -> int:
    """Convert a string into a validated TCP port number (1-65535)."""
    cleaned = text.strip()
    if not (cleaned.isascii() and cleaned.isdigit()):
        raise ValueError(
            f"Invalid port '{cleaned}'. Enter a whole number between {MIN_PORT} and {MAX_PORT}."
        )

    port = int(cleaned)
    if port < MIN_PORT or port > MAX_PORT:
        raise ValueError(
            f"Port {port} is out of range. Ports must be between {MIN_PORT} and {MAX_PORT}."
        )

    return port


def parse_ports(port_input: str) -> list[int]:
    """Parse a single port (e.g., '8000') or range (e.g., '20-25').

    Enforces valid TCP port bounds (1-65535) and a maximum of 100 ports.
    """
    cleaned = port_input.strip()

    if not cleaned:
        raise ValueError(
            "Port input cannot be empty. Enter a port (e.g., 8000) or range (e.g., 20-25)."
        )

    # Handle port range input such as "20-25"
    if "-" in cleaned:
        parts = cleaned.split("-")
        if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
            raise ValueError(
                f"Invalid port range '{cleaned}'. Use the format start-end (e.g., 20-25)."
            )

        start_port = parse_single_port(parts[0])
        end_port = parse_single_port(parts[1])

        if start_port > end_port:
            raise ValueError(
                f"Invalid port range '{cleaned}'. Start port ({start_port}) cannot be greater than end port ({end_port})."
            )

        port_count = end_port - start_port + 1
        if port_count > MAX_RANGE_SIZE:
            raise ValueError(
                f"Port range '{start_port}-{end_port}' contains {port_count} ports, "
                f"which exceeds the maximum limit of {MAX_RANGE_SIZE} ports."
            )

        return list(range(start_port, end_port + 1))

    # Handle single port input such as "8000"
    return [parse_single_port(cleaned)]


def format_port_label(ports: list[int]) -> str:
    """Return a readable label for either a single port or a port range."""
    if len(ports) == 1:
        return str(ports[0])
    return f"{ports[0]}-{ports[-1]}"


def format_port_result(port: int, is_open: bool) -> str:
    """Format a single port scan result using uppercase OPEN/CLOSED labels."""
    status = "OPEN" if is_open else "CLOSED"
    return f"Port {port} : {status}"


def check_port(host: str, port: int, timeout: float = SOCKET_TIMEOUT) -> bool:
    """Check if a TCP port on host is open.

    Creates a fresh IPv4 TCP socket (AF_INET, SOCK_STREAM), applies a timeout,
    and uses connect_ex() so connection refusals return an error code instead
    of raising an exception. The context manager ensures the socket is always closed.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            result = sock.connect_ex((host, port))
            return result == 0
        except socket.gaierror:
            # Propagate DNS resolution failures so callers show a clear message.
            raise
        except OSError:
            return False


def confirm_authorized_host(host: str) -> bool:
    """Require explicit confirmation when scanning a host outside practice defaults."""
    if host.lower() in AUTHORIZED_PRACTICE_HOSTS:
        return True

    print()
    print(f"Notice: '{host}' is not one of the default practice hosts")
    print("(127.0.0.1, localhost, scanme.nmap.org).")
    answer = input("Do you have explicit permission to scan this host? (y/N): ").strip().lower()
    return answer in {"y", "yes"}


def main() -> int:
    """Run the interactive Port Status Checker terminal workflow."""
    print_banner()

    try:
        raw_host = input("Enter host (e.g., 127.0.0.1): ")
        host = validate_host(raw_host)
        target_ip = resolve_host(host)

        if not confirm_authorized_host(host):
            print("\nScan cancelled. Only scan systems you own or have permission to test.")
            return 0

        raw_ports = input("Enter port or range (e.g., 8000 or 20-25): ")
        ports = parse_ports(raw_ports)
    except ValueError as exc:
        print(f"\nError: {exc}")
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\n\nScan cancelled by user.")
        return 0

    print()
    print(f"Host: {host}")
    print(f"Ports: {format_port_label(ports)}")
    print()
    print("Scanning...")
    print()

    open_count = 0
    closed_count = 0

    try:
        for port in ports:
            is_open = check_port(target_ip, port)
            print(format_port_result(port, is_open))
            if is_open:
                open_count += 1
            else:
                closed_count += 1
    except socket.gaierror:
        print(f"\nError: Could not resolve hostname '{host}'.")
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\n\nScan interrupted by user.")
        return 0

    print()
    print("Scan completed.")
    if len(ports) > 1:
        print(f"Summary: {open_count} OPEN, {closed_count} CLOSED ({len(ports)} total)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
