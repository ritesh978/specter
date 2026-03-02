import dns.resolver
import dns.exception


class DNSEnumerator:
    """
    Performs DNS record enumeration with optional rate limiting.
    """

    RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT"]

    def __init__(self, domain, rate_limiter=None):
        self.domain = domain
        self.rate_limiter = rate_limiter

    def enumerate(self):
        results = {}

        resolver = dns.resolver.Resolver()
        resolver.lifetime = 5  # Timeout per query

        for record_type in self.RECORD_TYPES:
            # Apply rate limiting if enabled
            if self.rate_limiter:
                self.rate_limiter.wait()

            try:
                answers = resolver.resolve(self.domain, record_type)

                records = []
                for rdata in answers:
                    records.append(str(rdata))

                if records:
                    results[record_type] = records

            except (dns.resolver.NoAnswer,
                    dns.resolver.NXDOMAIN,
                    dns.resolver.NoNameservers,
                    dns.exception.Timeout):
                # Silently ignore missing record types
                continue

            except Exception:
                # Catch any unexpected DNS parsing issues
                continue

        return results
