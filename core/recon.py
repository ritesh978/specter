import subprocess
import xml.etree.ElementTree as ET
import os
import tempfile
import logging


class ReconScanner:
    """
    Handles infrastructure reconnaissance using Nmap
    and parses structured XML output.
    """

    def __init__(self, target, profile="quick"):
        self.target = target
        self.profile = profile
        self.output_file = None

    # --------------------------------------------------
    # Run Nmap Scan
    # --------------------------------------------------
    def run_scan(self):
        """
        Executes Nmap scan with proper error handling.
        """
        with tempfile.NamedTemporaryFile(delete=False, suffix=".xml") as tmp:
            self.output_file = tmp.name

        command = self._build_command()

        logging.info(f"Running Nmap scan against {self.target}")

        try:
            result = subprocess.run(
                command,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=180
            )

            if result.returncode != 0:
                raise RuntimeError("Nmap scan failed.")

        except subprocess.TimeoutExpired:
            raise RuntimeError("Nmap scan timed out.")

        except FileNotFoundError:
            raise RuntimeError("Nmap is not installed or not found in PATH.")

    # --------------------------------------------------
    # Parse XML Output
    # --------------------------------------------------
    def parse_results(self):
        """
        Parses Nmap XML output into structured dictionary.
        """
        if not self.output_file or not os.path.exists(self.output_file):
            raise RuntimeError("Scan output file not found.")

        results = {
            "host": self.target,
            "ports": [],
            "os": None
        }

        try:
            tree = ET.parse(self.output_file)
            root = tree.getroot()

            # -----------------------------
            # Extract Open Ports
            # -----------------------------
            for host in root.findall("host"):
                for port in host.findall(".//port"):
                    state_elem = port.find("state")
                    if state_elem is None:
                        continue

                    state = state_elem.get("state")
                    if state != "open":
                        continue

                    service = port.find("service")

                    results["ports"].append({
                        "port": int(port.get("portid")),
                        "service": service.get("name", "") if service is not None else "",
                        "version": service.get("version", "") if service is not None else ""
                    })

                # -----------------------------
                # Extract OS Detection (if available)
                # -----------------------------
                os_elem = host.find("os")
                if os_elem is not None:
                    osmatch = os_elem.find("osmatch")
                    if osmatch is not None:
                        results["os"] = osmatch.get("name")

        except ET.ParseError:
            raise RuntimeError("Failed to parse Nmap XML output.")

        finally:
            # Clean up temporary XML file
            if os.path.exists(self.output_file):
                os.remove(self.output_file)

        return results

    # --------------------------------------------------
    # Build Nmap Command
    # --------------------------------------------------
    def _build_command(self):
        """
        Builds Nmap command based on selected profile.
        """
        base_command = [
            "nmap",
            "-sV",       # Service version detection
            "-T4",       # Faster timing
            "-Pn",       # Skip host discovery (more reliable)
            "-oX", self.output_file
        ]

        if self.profile == "full":
            # Full scan includes:
            # - All ports
            # - OS detection
            return base_command + ["-p-", "-O", self.target]

        return base_command + [self.target]
