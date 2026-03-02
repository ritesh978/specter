import time
import sys
from colorama import Fore, Style, init

init(autoreset=True)


class Banner:

    @staticmethod
    def _type(text, delay=0.01, color=Fore.GREEN):
        for char in text:
            sys.stdout.write(color + char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

    @staticmethod
    def _boot():
        steps = [
            "[+] Initializing SPECTER Core...",
            "[+] Loading Passive Intelligence Module...",
            "[+] Activating DNS Recon Engine...",
            "[+] Engaging Surface Scanner...",
            "[+] Correlation Engine Online...",
            "[+] Risk Modeling Framework Ready...",
            "[✓] SPECTER Operational."
        ]

        for step in steps:
            Banner._type(step, 0.01, Fore.YELLOW)
            time.sleep(0.15)

        print()

    @staticmethod
    def display():

        Banner._boot()

        print(Fore.RED + "╔" + "═" * 84 + "╗")

        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ███████╗██████╗ ███████╗ ██████╗████████╗███████╗██████╗     "
            + Fore.RED + "║"
        )
        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ██╔════╝██╔══██╗██╔════╝██╔════╝╚══██╔══╝██╔════╝██╔══██╗    "
            + Fore.RED + "║"
        )
        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ███████╗██████╔╝█████╗  ██║        ██║   █████╗  ██████╔╝    "
            + Fore.RED + "║"
        )
        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ╚════██║██╔═══╝ ██╔══╝  ██║        ██║   ██╔══╝  ██╔══██╗    "
            + Fore.RED + "║"
        )
        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ███████║██║     ███████╗╚██████╗   ██║   ███████╗██║  ██║    "
            + Fore.RED + "║"
        )
        print(
            Fore.RED + "║" +
            Fore.CYAN +
            "   ╚══════╝╚═╝     ╚══════╝ ╚═════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝    "
            + Fore.RED + "║"
        )

        print(Fore.RED + "╠" + "═" * 84 + "╣")

        print(
            Fore.MAGENTA +
            "║  SPECTER – Offensive Surface Intelligence Platform  v3.0"
            + " " * 23 + Fore.RED + "║"
        )

        print(
            Fore.GREEN +
            "║  Passive Recon  •  DNS Enumeration  •  Active Surface Mapping"
            + " " * 16 + Fore.RED + "║"
        )

        print(
            Fore.GREEN +
            "║  Correlation Engine  •  Risk Modeling  •  Surface Analytics"
            + " " * 10 + Fore.RED + "║"
        )

        print(Fore.RED + "╚" + "═" * 84 + "╝\n")
