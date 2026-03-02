class Correlator:
    def __init__(self, recon_data, web_data):
        self.recon = recon_data
        self.web = web_data

    def correlate(self):
        correlated_findings = []

        ports = self.recon.get("ports", [])
        web_findings = self.web.get("web_findings", [])

        for port_data in ports:
            if port_data["service"] in ["http", "https"]:
                port = port_data["port"]
                version = port_data["version"]

                for web_issue in web_findings:
                    if web_issue["port"] == port:
                        correlated_findings.append({
                            "service": "Web Server",
                            "port": port,
                            "version": version,
                            "issues": web_issue["issues"],
                            "analysis": "Exposed web service with missing security headers increases risk of client-side attacks."
                        })

        return correlated_findings
