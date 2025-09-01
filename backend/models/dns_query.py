from dataclasses import dataclass
from datetime import datetime

@dataclass
class DNSQuery:
    """Data model for a DNS query."""
    domain: str
    query_type: str  # e.g., 'A', 'AAAA', 'CNAME'
    source_ip: str
    timestamp: datetime = datetime.now()
    response: str = None  # Resolved IP or error

    def to_dict(self):
        return {
            'domain': self.domain,
            'query_type': self.query_type,
            'source_ip': self.source_ip,
            'timestamp': self.timestamp.isoformat(),
            'response': self.response
        }