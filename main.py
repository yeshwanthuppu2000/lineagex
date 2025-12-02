
import os
from flask import Flask, jsonify, render_template, request, session, redirect, url_for
from werkzeug.security import check_password_hash
from src.database import get_user_by_username, get_all_users, create_user, update_user, delete_user
from src.user_management import register_commands
from src.features import get_user_activity, get_user_permissions, get_system_health
from functools import wraps
import datetime

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.urandom(24)

register_commands(app)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("role") != "admin":
            return jsonify({"error": "Unauthorized"}), 403
        return f(*args, **kwargs)
    return decorated_function

@app.route("/login", methods=["GET"])
def login():
    return render_template("login.html")

@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = get_user_by_username(username)

    if user and check_password_hash(user['password'], password):
        session["username"] = user["username"]
        session["role"] = user["role"]
        if user["role"] == "admin":
            return jsonify({"success": True, "redirect": "/admin"})
        else:
            return jsonify({"success": True, "redirect": "/extract_lineage"})
    else:
        return jsonify({"success": False, "message": "Invalid username or password"})

@app.route("/logout")
def logout():
    session.pop("username", None)
    session.pop("role", None)
    return redirect(url_for("login"))

@app.route("/")
def index():
    if "username" not in session:
        return redirect(url_for("login"))
    if session.get("role") == "admin":
        return redirect(url_for("admin"))
    return redirect(url_for("extract_lineage"))

@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return redirect(url_for("login"))
    return render_template("admin.html")

@app.route("/extract_lineage")
def extract_lineage():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("extract_lineage.html")

@app.route("/api/extract_lineage", methods=["POST"])
def api_extract_lineage():
    if "username" not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    data = request.get_json()
    
    dummy_result = {
      "sources": ["dbo.Customers", "dbo.Addresses", "dbo.Orders"],
      "target": "Sales.DimCustomers",
      "transformations": [
        "Filter active customers",
        "Filter primary addresses",
        "Join Customers and Addresses",
        "Join Orders with Customers and Addresses",
        "Aggregate total orders",
        "Group by customer and address attributes",
        "Filter customers with orders"
      ],
      "summary": {
        "source_datasets": 3,
        "transformations": 7,
        "target_datasets": 1,
        "columns_tracked": 6
      },
      "process_flow_summary": {
        "source_technology": data.get("source_technology"),
        "target_technology": data.get("target_technology"),
        "job_name": data.get("process_name") or "Warehouse_Load_Daily",
        "extraction_time": datetime.datetime.now().strftime("%x, %I:%M:%S %p"),
        "total_sources": 3,
        "total_targets": 1,
        "transformation_steps": 7,
        "compliance_status": "Ready for Audit"
      }
    }
    return jsonify(dummy_result)

@app.route("/api/users", methods=["GET"])
@admin_required
def get_users():
    users = get_all_users()
    return jsonify([dict(ix) for ix in users])

@app.route("/api/users", methods=["POST"])
@admin_required
def api_create_user():
    data = request.get_json()
    try:
        create_user(
            username=data['username'],
            password=data['password'],
            email=data['email'],
            full_name=data['full_name'],
            role=data['role']
        )
        return jsonify({"success": True})
    except ValueError as e:
        return jsonify({"success": False, "message": str(e)})

@app.route("/api/users/<username>", methods=["PUT"])
@admin_required
def api_update_user(username):
    data = request.get_json()
    update_user(
        username=username,
        password=data.get('password'),
        email=data.get('email'),
        full_name=data.get('full_name'),
        role=data.get('role')
    )
    return jsonify({"success": True})

@app.route("/api/users/<username>", methods=["DELETE"])
@admin_required
def api_delete_user(username):
    delete_user(username)
    return jsonify({"success": True})

@app.route("/api/users/<username>/activity")
@admin_required
def api_get_user_activity(username):
    return get_user_activity(username)

@app.route("/api/users/<username>/permissions")
@admin_required
def api_get_user_permissions(username):
    return get_user_permissions(username)

@app.route("/api/system/health")
@admin_required
def api_get_system_health():
    return get_system_health()


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080, debug=True)
