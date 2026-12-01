from flask import Flask, render_template, request
from database import initialize_database, add_user, log_attack
from security import detect_sql_injection, validate_input
from capability import verify_capability
from werkzeug.security import generate_password_hash

app = Flask(__name__)

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/secure-operation", methods=["POST"])
def secure_operation():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    sensitive_data = request.form.get("sensitive_data", "")
    capability_code = request.form.get("capability_code", "")

    # Check all user-supplied data
    inputs = {
        "username": username,
        "password": password,
        "sensitive_data": sensitive_data
    }

    # Layer 1: Input validation
    for field, value in inputs.items():

        if not validate_input(value):

            return render_template(
                "index.html",
                message=f"Invalid {field} input.",
                status="error"
            )

    # Layer 2: SQL injection detection
    for field, value in inputs.items():

        detection = detect_sql_injection(value)

        if detection["is_attack"]:

            log_attack(
                value,
                f"SQL Injection detected in {field}: {detection['reason']}",
                detection["risk"]
            )

            return render_template(
                "index.html",
                message="SQL injection attempt detected and blocked!",
                status="blocked"
            )

    # Layer 3: Capability authorization
    if not verify_capability(capability_code):

        return render_template(
            "index.html",
            message="Access denied! Invalid capability code.",
            status="error"
        )

    # Layer 4: Secure storage
    password_hash = generate_password_hash(password)

    result = add_user(
        username,
        password_hash,
        sensitive_data
    )

    if result:

        return render_template(
            "index.html",
            message="Data stored securely! AES-256 encryption applied.",
            status="success"
        )

    return render_template(
        "index.html",
        message="Username already exists.",
        status="error"
    )


if __name__ == "__main__":
    app.run(debug=True)