from typing import List
from .dns_query import DNSQuery

class ThreatAnalyzer:
    """Logic for analyzing DNS queries for threats."""
    KNOWN_MALICIOUS_DOMAINS = ['malicious.example.com', 'phishing.site']

    @staticmethod
    def analyze(queries: List[DNSQuery]) -> List[str]:
        threats = []
        for query in queries:
            if query.domain in ThreatAnalyzer.KNOWN_MALICIOUS_DOMAINS:
                threats.append(f"Threat detected: Malicious domain {query.domain} queried from {query.source_ip}")
            # Add more analysis logic, e.g., frequency checks, anomaly detection
        return threats