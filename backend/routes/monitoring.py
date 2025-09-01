from flask import Blueprint, jsonify
from ..services.threat_detector import ThreatDetector
from ..services.dns_monitor import DNSMonitor

monitoring_bp = Blueprint('monitoring', __name__)

monitor = DNSMonitor()
detector = ThreatDetector(monitor)

@monitoring_bp.route('/threats', methods=['GET'])
def get_threats():
    threats = detector.detect_threats()
    return jsonify(threats)