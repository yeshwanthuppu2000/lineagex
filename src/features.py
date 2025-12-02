from flask import jsonify
import datetime


def get_user_activity(username):
    """Fetches dummy user activity data."""
    return jsonify([
        {"timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "activity": "Logged in"},
        {"timestamp": (datetime.datetime.now() - datetime.timedelta(hours=1)).strftime("%Y-%m-%d %H:%M:%S"), "activity": "Extracted data lineage"},
        {"timestamp": (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"), "activity": "Updated profile"}
    ])

def get_user_permissions(username):
    """Fetches dummy user permissions."""
    return jsonify({
        "data_extraction": True,
        "user_management": False,
        "system_monitoring": False,
        "billing_access": True
    })

def get_system_health():
    """Fetches dummy system health data."""
    return jsonify({
        "cpu_usage": "15%",
        "memory_usage": "60%",
        "database_status": "Online",
        "last_backup": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
