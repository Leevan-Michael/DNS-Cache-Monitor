import time
from typing import List
from ..models.dns_query import DNSQuery

class DNSMonitor:
    """Service for monitoring DNS queries."""
    def __init__(self):
        self.queries: List[DNSQuery] = []

    def start_monitoring(self):
        # Simulate monitoring; in production, use dnspython or scapy to capture real DNS traffic
        print("Starting DNS monitoring...")
        while True:
            # Simulated query
            simulated_query = DNSQuery(domain="example.com", query_type="A", source_ip="192.168.1.1", response="93.184.216.34")
            self.queries.append(simulated_query)
            time.sleep(5)  # Simulate interval

    def get_queries(self) -> List[DNSQuery]:
        return self.queries