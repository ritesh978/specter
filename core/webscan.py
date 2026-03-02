import requests
from requests.exceptions import RequestException


class WebScanner:
    """
    Performs web-layer misconfiguration analysis:
    - Detects missing security headers
    - Supports optional rate limiting
    """

    SECURITY_HEADERS = {
        "Content-Security-Policy": "Missing CSP",
        "X-Frame-Options": "Missing X-Frame-Options",
        "X-Content-Type-Options": "Missing X-Content-Type-Options",
    }

    def __init__(self, target, ports, rate_limiter=None):
        self.target = target
        self.ports = ports
        self.rate_limiter = rate_limiter

        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "OffensiveSurfaceIntel/2.0"
        })

        # Disable SSL warnings cleanly
        requests.packages.urllib3.disable_warnings()

    def scan(self):
        results = {"web_findings": []}

        for port_data in self.ports:
            service = port_data.get("service", "")
            port = port_data.get("port")

            # Only scan HTTP-related services
            if service not in ["http", "https", "http-proxy"]:
                continue

            scheme = "https" if port == 443 or service == "https" else "http"
            url = f"{scheme}://{self.target}:{port}"

            # Apply rate limiting if enabled
            if self.rate_limiter:
                self.rate_limiter.wait()

            try:
                response = self.session.get(
                    url,
                    timeout=5,
                    allow_redirects=True,
                    verify=False
                )

                # Skip unreachable or error responses
                if response.status_code >= 400:
                    continue

                headers = response.headers
                missing_headers = self._check_security_headers(headers)

                if missing_headers:
                    results["web_findings"].append({
                        "port": port,
                        "url": url,
                        "issues": missing_headers
                    })

            except RequestException:
                # Ignore connection issues silently
                continue

            except Exception:
                continue

        return results

    def _check_security_headers(self, headers):
        """
        Checks for missing security headers.
        """
        missing = []

        for header, message in self.SECURITY_HEADERS.items():
            if header not in headers:
                missing.append(message)

        return missing
