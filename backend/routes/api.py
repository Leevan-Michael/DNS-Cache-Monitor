from flask import Blueprint, jsonify
from ..services.dns_monitor import DNSMonitor

api_bp = Blueprint('api', __name__)

monitor = DNSMonitor()  # Singleton for simplicity

@api_bp.route('/queries', methods=['GET'])
def get_queries():
    queries = [q.to_dict() for q in monitor.get_queries()]
    return jsonify(queries)