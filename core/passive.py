import requests
import logging
import re


class PassiveRecon:
    """
    Performs passive reconnaissance using crt.sh
    and filters invalid entries.
    """

    CRT_URL = "https://crt.sh/"

    def __init__(self, domain):
        self.domain = domain

    def enumerate_subdomains(self):
        params = {
            "q": f"%.{self.domain}",
            "output": "json"
        }

        try:
            response = requests.get(self.CRT_URL, params=params, timeout=10)

            if response.status_code != 200:
                return []

            data = response.json()
            valid_subdomains = set()

            for entry in data:
                name = entry.get("name_value")
                if not name:
                    continue

                for sub in name.split("\n"):
                    sub = sub.strip().lower()

                    # Skip emails
                    if "@" in sub:
                        continue

                    # Skip wildcards
                    if sub.startswith("*."):
                        continue

                    # Skip certificate descriptions
                    if " " in sub:
                        continue

                    # Valid hostname pattern
                    if re.match(r"^[a-z0-9.-]+\.[a-z]{2,}$", sub):
                        if sub.endswith(self.domain):
                            valid_subdomains.add(sub)

            return sorted(valid_subdomains)

        except Exception:
            return []
