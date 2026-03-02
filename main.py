import argparse
import time
import json
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

from core.passive import PassiveRecon
from core.recon import ReconScanner
from core.webscan import WebScanner
from core.correlate import Correlator
from core.risk import RiskEngine
from core.output import TerminalOutput
from core.dns_enum import DNSEnumerator
from core.summary import SurfaceSummary
from core.banner import Banner
from core.spinner import Spinner
from core.ratelimiter import RateLimiter

# Suppress noisy warnings
logging.basicConfig(level=logging.ERROR)


# --------------------------------------------------
# Full Scan Pipeline Per Target
# --------------------------------------------------
def scan_target(t, profile, rate_limiter):
    print(f"\nScanning Target: {t}")

    spinner = Spinner(f"Scanning {t}")
    spinner.start()

    try:
        # DNS Enumeration (rate limited)
        dns_enum = DNSEnumerator(t, rate_limiter)
        dns_results = dns_enum.enumerate()

        # Active Recon
        scanner = ReconScanner(t, profile=profile)
        scanner.run_scan()
        recon_results = scanner.parse_results()

        # Web Scan (rate limited)
        web_results = WebScanner(
            t,
            recon_results["ports"],
            rate_limiter
        ).scan()

        correlated = Correlator(recon_results, web_results).correlate()
        risk = RiskEngine(recon_results, correlated).calculate()

    finally:
        spinner.stop()

    print(f"[+] {t} Scan Complete")

    final_data = {
        "dns": dns_results,
        "recon": recon_results,
        "web": web_results,
        "correlated_intelligence": correlated,
        "risk": risk
    }

    TerminalOutput(final_data).display()
    return final_data


# --------------------------------------------------
# Main
# --------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Offensive Surface Intelligence Platform"
    )

    parser.add_argument("--target", required=True)
    parser.add_argument("--profile", choices=["quick", "full"], default="quick")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--no-passive", action="store_true")
    parser.add_argument("--export-json", action="store_true")

    # ✅ NEW: Subdomain limit
    parser.add_argument(
        "--subdomain-limit",
        type=int,
        default=None,
        help="Limit number of discovered subdomains to scan"
    )

    # ✅ NEW: Rate limiting
    parser.add_argument(
        "--rate-limit",
        type=float,
        default=0,
        help="Minimum delay (seconds) between outbound requests"
    )

    args = parser.parse_args()

    Banner.display()

    start_time = time.time()
    targets = [args.target]

    # Create rate limiter instance
    rate_limiter = RateLimiter(args.rate_limit)

    # -------------------------
    # Passive Recon
    # -------------------------
    if not args.no_passive:
        print("[*] Performing Passive Recon (crt.sh)...")

        # Rate limit crt.sh request
        rate_limiter.wait()

        passive = PassiveRecon(args.target)
        subdomains = passive.enumerate_subdomains()

        if subdomains:
            print(f"[+] Found {len(subdomains)} valid subdomains")

            # Apply subdomain limit if set
            if args.subdomain_limit:
                subdomains = subdomains[:args.subdomain_limit]
                print(f"[+] Limiting to {len(subdomains)} subdomains")

            print()
            targets.extend(subdomains)
        else:
            print("[+] No valid subdomains discovered\n")

    targets = list(set(targets))

    # -------------------------
    # Parallel Scanning
    # -------------------------
    all_results = []

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [
            executor.submit(scan_target, t, args.profile, rate_limiter)
            for t in targets
        ]

        for future in as_completed(futures):
            try:
                all_results.append(future.result())
            except Exception as e:
                print(f"[!] Scan error: {e}")

    # -------------------------
    # Global Aggregate Summary
    # -------------------------
    print("\n" + "=" * 70)
    print(" GLOBAL ATTACK SURFACE SUMMARY ")
    print("=" * 70)

    summary = SurfaceSummary(all_results).generate()

    print(f"\nTargets Scanned : {summary['total_targets']}")
    print(f"Open Ports      : {summary['total_ports']}")
    print(f"Web Issues      : {summary['total_web_issues']}")

    print("\nRisk Distribution:")
    for level in ["Critical", "High", "Medium", "Low"]:
        if level in summary["risk_distribution"]:
            print(f"  {level:<8} : {summary['risk_distribution'][level]}")

    print("\nHighest Risk Target:")
    print(f"  {summary['highest_risk'][0]}  →  {summary['highest_risk'][1]}")

    print("\nTop Services:")
    for service, count in summary["top_services"]:
        print(f"  {service:<12} : {count}")

    print("=" * 70)

    # -------------------------
    # JSON Export
    # -------------------------
    if args.export_json:
        filename = f"summary_{args.target.replace('.', '_')}.json"
        with open(filename, "w") as f:
            json.dump(summary, f, indent=4)
        print(f"\n[+] Summary exported to {filename}")

    duration = round(time.time() - start_time, 2)
    print(f"\n[*] Scan completed in {duration} seconds\n")


if __name__ == "__main__":
    main()
