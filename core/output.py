from colorama import Fore, Style, init

init(autoreset=True)


class TerminalOutput:
    """
    Handles structured CLI display of scan results
    with professional color formatting.
    """

    def __init__(self, data):
        self.data = data

    def display(self):
        self._print_banner()
        self._print_dns()
        self._print_ports()
        self._print_web_findings()
        self._print_correlation()
        self._print_risk()

    # --------------------------------------------------
    # Banner
    # --------------------------------------------------
    def _print_banner(self):
        print(Fore.CYAN + "\n" + "=" * 60)
        print(Fore.CYAN + " OFFENSIVE SURFACE INTELLIGENCE RESULTS ")
        print(Fore.CYAN + "=" * 60)
        print(Fore.BLUE + f"Target: {self.data.get('recon', {}).get('host', 'N/A')}")
        print(Fore.CYAN + "=" * 60)

    # --------------------------------------------------
    # DNS Records
    # --------------------------------------------------
    def _print_dns(self):
        dns = self.data.get("dns", {})

        print(Fore.BLUE + "\n[+] DNS Records:")

        if not dns:
            print(Fore.YELLOW + "  No DNS records found.")
            return

        for record_type, values in dns.items():
            print(Fore.CYAN + f"  {record_type}:")
            for value in values:
                print(f"     - {value}")

    # --------------------------------------------------
    # Open Ports
    # --------------------------------------------------
    def _print_ports(self):
        ports = self.data.get("recon", {}).get("ports", [])

        print(Fore.BLUE + "\n[+] Open Ports:")

        if not ports:
            print(Fore.YELLOW + "  No open ports detected.")
            return

        for port in ports:
            version = port.get("version", "")
            print(Fore.GREEN + f"  - {port.get('port')} ({port.get('service')}) {version}")

    # --------------------------------------------------
    # Web Findings
    # --------------------------------------------------
    def _print_web_findings(self):
        findings = self.data.get("web", {}).get("web_findings", [])

        print(Fore.BLUE + "\n[+] Web Findings:")

        if not findings:
            print(Fore.GREEN + "  No web-layer issues detected.")
            return

        for f in findings:
            print(Fore.YELLOW + f"  Port {f.get('port')}:")
            for issue in f.get("issues", []):
                print(Fore.RED + f"     - {issue}")

    # --------------------------------------------------
    # Attack Path Correlation
    # --------------------------------------------------
    def _print_correlation(self):
        correlated = self.data.get("correlated_intelligence", [])

        print(Fore.BLUE + "\n[+] Attack Path Analysis:")

        if not correlated:
            print(Fore.GREEN + "  No correlated attack paths identified.")
            return

        for item in correlated:
            print(Fore.YELLOW + f"\n  {self.data.get('recon', {}).get('host')}")
            print(Fore.YELLOW + f"    └── Port {item.get('port')}")
            print(Fore.RED + f"          └── {', '.join(item.get('issues', []))}")
            print(Fore.RED + "                └── Potential Client-Side Risk")

    # --------------------------------------------------
    # Risk Summary
    # --------------------------------------------------
    def _print_risk(self):
        risk = self.data.get("risk", {})
        score = risk.get("risk_score", 0)
        level = risk.get("risk_level", "Unknown")

        print(Fore.BLUE + "\n[+] Risk Assessment:")

        # Color by severity
        if level == "Critical":
            color = Fore.RED
        elif level == "High":
            color = Fore.RED
        elif level == "Medium":
            color = Fore.YELLOW
        else:
            color = Fore.GREEN

        print(Fore.WHITE + f"  Score: {score}")
        print(color + f"  Level: {level}")
        print(Fore.CYAN + "\n" + "=" * 60)
