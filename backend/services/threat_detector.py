from typing import List
from ..models.dns_query import DNSQuery
from ..models.threat_analyzer import ThreatAnalyzer

class ThreatDetector:
    """Service for detecting threats in DNS queries."""
    def __init__(self, monitor):
        self.monitor = monitor

    def detect_threats(self) -> List[str]:
        queries = self.monitor.get_queries()
        return ThreatAnalyzer.analyze(queries)