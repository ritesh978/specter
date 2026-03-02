from collections import Counter


class SurfaceSummary:
    """
    Aggregates scan results across multiple targets.
    """

    def __init__(self, all_results):
        self.all_results = all_results

    def generate(self):
        total_targets = len(self.all_results)
        total_ports = 0
        total_web_issues = 0
        risk_distribution = Counter()
        service_counter = Counter()
        highest_risk = ("None", "Low")

        risk_order = ["Low", "Medium", "High", "Critical"]

        for result in self.all_results:
            host = result["recon"]["host"]

            ports = result["recon"].get("ports", [])
            total_ports += len(ports)

            for port in ports:
                service_counter[port.get("service", "unknown")] += 1

            web_findings = result["web"].get("web_findings", [])
            total_web_issues += sum(len(f.get("issues", [])) for f in web_findings)

            risk_level = result["risk"].get("risk_level", "Low")
            risk_distribution[risk_level] += 1

            # Track highest risk target
            if risk_order.index(risk_level) > risk_order.index(highest_risk[1]):
                highest_risk = (host, risk_level)

        return {
            "total_targets": total_targets,
            "total_ports": total_ports,
            "total_web_issues": total_web_issues,
            "risk_distribution": dict(risk_distribution),
            "highest_risk": highest_risk,
            "top_services": service_counter.most_common(5)
        }
