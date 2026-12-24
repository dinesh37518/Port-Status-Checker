"""Automated tests for Port Status Checker.

Run from the project root with:
    python -m unittest discover -s tests -v
"""

import io
import socket
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

# Ensure port_checker.py in the project root can be imported reliably.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import port_checker  # noqa: E402


class TestHostValidationAndResolution(unittest.TestCase):
    """Tests for host validation and DNS resolution error handling."""

    def test_valid_hosts_are_trimmed(self):
        self.assertEqual(port_checker.validate_host("127.0.0.1"), "127.0.0.1")
        self.assertEqual(port_checker.validate_host("  localhost  "), "localhost")
        self.assertEqual(
            port_checker.validate_host("scanme.nmap.org"),
            "scanme.nmap.org",
        )

    def test_invalid_host_formats(self):
        invalid_hosts = ["", "   ", "http://127.0.0.1", "https://scanme.nmap.org", "bad host"]
        for host in invalid_hosts:
            with self.subTest(host=host):
                with self.assertRaises(ValueError):
                    port_checker.validate_host(host)

    def test_resolve_loopback_ip(self):
        self.assertEqual(port_checker.resolve_host("127.0.0.1"), "127.0.0.1")

    def test_resolve_invalid_hostname_raises_value_error(self):
        with patch("port_checker.socket.gethostbyname", side_effect=socket.gaierror("DNS failed")):
            with self.assertRaises(ValueError) as ctx:
                port_checker.resolve_host("nonexistent.invalid")
        self.assertIn("Could not resolve hostname 'nonexistent.invalid'", str(ctx.exception))

    def test_resolve_unicode_error_raises_value_error(self):
        with patch("port_checker.socket.gethostbyname", side_effect=UnicodeError("label too long")):
            with self.assertRaises(ValueError) as ctx:
                port_checker.resolve_host("a" * 70)
        self.assertIn("Could not resolve hostname", str(ctx.exception))


class TestPortParsing(unittest.TestCase):
    """Tests for single-port and port-range parsing and safety limits."""

    def test_valid_single_ports(self):
        self.assertEqual(port_checker.parse_ports("1"), [1])
        self.assertEqual(port_checker.parse_ports("8000"), [8000])
        self.assertEqual(port_checker.parse_ports(" 65535 "), [65535])

    def test_invalid_single_ports(self):
        invalid_inputs = ["", "   ", "0", "65536", "+80", "abc", "80.5", "80 81", "٢٢"]
        for raw in invalid_inputs:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    port_checker.parse_ports(raw)

    def test_valid_port_ranges(self):
        self.assertEqual(port_checker.parse_ports("20-25"), [20, 21, 22, 23, 24, 25])
        self.assertEqual(port_checker.parse_ports("20 - 25"), [20, 21, 22, 23, 24, 25])
        self.assertEqual(port_checker.parse_ports("80-80"), [80])
        self.assertEqual(len(port_checker.parse_ports("1-100")), 100)

    def test_invalid_port_ranges(self):
        invalid_ranges = [
            "25-20",
            "20-",
            "-25",
            "20-25-30",
            "abc-25",
            "20-xyz",
            "0-10",
            "65530-65540",
            "-",
        ]
        for raw in invalid_ranges:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    port_checker.parse_ports(raw)

    def test_range_exceeding_100_ports_is_rejected(self):
        with self.assertRaises(ValueError) as ctx:
            port_checker.parse_ports("1-101")
        self.assertIn("101", str(ctx.exception))
        self.assertIn("100", str(ctx.exception))

        with self.assertRaises(ValueError):
            port_checker.parse_ports("1000-1200")


class TestFormattingAndSocketCheck(unittest.TestCase):
    """Tests for output formatting and TCP socket connection checks."""

    def test_format_port_result_uppercase(self):
        self.assertEqual(port_checker.format_port_result(8000, True), "Port 8000 : OPEN")
        self.assertEqual(port_checker.format_port_result(20, False), "Port 20 : CLOSED")

    def test_format_port_label(self):
        self.assertEqual(port_checker.format_port_label([8000]), "8000")
        self.assertEqual(port_checker.format_port_label([20, 21, 22]), "20-22")

    def test_check_port_sets_timeout_and_closes_socket(self):
        mock_sock = MagicMock()
        mock_sock.__enter__.return_value = mock_sock
        mock_sock.connect_ex.return_value = 0

        with patch("port_checker.socket.socket", return_value=mock_sock) as mock_socket_cls:
            is_open = port_checker.check_port("127.0.0.1", 8000)

        self.assertTrue(is_open)
        mock_socket_cls.assert_called_once_with(socket.AF_INET, socket.SOCK_STREAM)
        mock_sock.settimeout.assert_called_once_with(1.0)
        mock_sock.connect_ex.assert_called_once_with(("127.0.0.1", 8000))
        mock_sock.__exit__.assert_called_once()

    def test_check_port_returns_false_on_nonzero_and_oserror(self):
        mock_sock = MagicMock()
        mock_sock.__enter__.return_value = mock_sock
        mock_sock.connect_ex.return_value = 111

        with patch("port_checker.socket.socket", return_value=mock_sock):
            self.assertFalse(port_checker.check_port("127.0.0.1", 8000))

        mock_sock.connect_ex.side_effect = TimeoutError("timed out")
        with patch("port_checker.socket.socket", return_value=mock_sock):
            self.assertFalse(port_checker.check_port("127.0.0.1", 8000))

    def test_check_port_propagates_gaierror(self):
        mock_sock = MagicMock()
        mock_sock.__enter__.return_value = mock_sock
        mock_sock.connect_ex.side_effect = socket.gaierror("name resolution failed")

        with patch("port_checker.socket.socket", return_value=mock_sock):
            with self.assertRaises(socket.gaierror):
                port_checker.check_port("nonexistent.invalid", 8000)

    def test_check_port_open_then_closed_with_real_local_server(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.bind(("127.0.0.1", 0))
            server.listen(1)
            port = server.getsockname()[1]

            self.assertTrue(port_checker.check_port("127.0.0.1", port))

        # After closing the server socket, the same port should report CLOSED.
        self.assertFalse(port_checker.check_port("127.0.0.1", port))


class TestCLIWorkflow(unittest.TestCase):
    """End-to-end tests for the interactive terminal workflow."""

    def _run_main(self, inputs: list[str]) -> tuple[int, str]:
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", buffer):
            exit_code = port_checker.main()
        return exit_code, buffer.getvalue()

    def test_single_open_port_real_server(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.bind(("127.0.0.1", 0))
            server.listen(1)
            port = server.getsockname()[1]

            exit_code, output = self._run_main(["127.0.0.1", str(port)])

        self.assertEqual(exit_code, 0)
        self.assertIn("PORT STATUS CHECKER", output)
        self.assertIn("Host: 127.0.0.1", output)
        self.assertIn(f"Ports: {port}", output)
        self.assertIn("Scanning...", output)
        self.assertIn(f"Port {port} : OPEN", output)
        self.assertIn("Scan completed.", output)

    def test_port_range_scan_output(self):
        with patch("port_checker.check_port", return_value=False):
            exit_code, output = self._run_main(["127.0.0.1", "20-25"])

        self.assertEqual(exit_code, 0)
        self.assertIn("Host: 127.0.0.1", output)
        self.assertIn("Ports: 20-25", output)
        for port in range(20, 26):
            self.assertIn(f"Port {port} : CLOSED", output)
        self.assertIn("Scan completed.", output)
        self.assertIn("Summary: 0 OPEN, 6 CLOSED (6 total)", output)

    def test_invalid_hostname_prints_friendly_error(self):
        with patch("port_checker.socket.gethostbyname", side_effect=socket.gaierror("DNS failed")):
            exit_code, output = self._run_main(["invalid-host-name.invalid"])

        self.assertEqual(exit_code, 1)
        self.assertIn("Error: Could not resolve hostname 'invalid-host-name.invalid'", output)
        self.assertNotIn("Traceback", output)

    def test_invalid_port_prints_friendly_error(self):
        exit_code, output = self._run_main(["127.0.0.1", "99999"])
        self.assertEqual(exit_code, 1)
        self.assertIn("Error:", output)
        self.assertIn("out of range", output)

    def test_invalid_range_prints_friendly_error(self):
        exit_code, output = self._run_main(["127.0.0.1", "25-20"])
        self.assertEqual(exit_code, 1)
        self.assertIn("Error:", output)
        self.assertIn("Invalid port range", output)

    def test_range_over_100_prints_friendly_error(self):
        exit_code, output = self._run_main(["127.0.0.1", "1-101"])
        self.assertEqual(exit_code, 1)
        self.assertIn("Error:", output)
        self.assertIn("maximum limit of 100 ports", output)

    def test_non_practice_host_requires_confirmation(self):
        with patch("port_checker.socket.gethostbyname", return_value="93.184.216.34"), patch(
            "port_checker.check_port"
        ) as mock_check:
            exit_code, output = self._run_main(["example.com", "n"])

        self.assertEqual(exit_code, 0)
        self.assertIn("Scan cancelled", output)
        mock_check.assert_not_called()

    def test_non_practice_host_confirmed_proceeds(self):
        with patch("port_checker.socket.gethostbyname", return_value="93.184.216.34"), patch(
            "port_checker.check_port", return_value=False
        ) as mock_check:
            exit_code, output = self._run_main(["example.com", "y", "80"])

        self.assertEqual(exit_code, 0)
        mock_check.assert_called_once_with("93.184.216.34", 80)
        self.assertIn("Port 80 : CLOSED", output)

    def test_keyboard_interrupt_handled_gracefully(self):
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=KeyboardInterrupt), patch("sys.stdout", buffer):
            exit_code = port_checker.main()

        self.assertEqual(exit_code, 0)
        self.assertIn("Scan cancelled by user.", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
