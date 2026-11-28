import argparse
from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)
app.config["MODE"] = "local"


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/ping")
def ping():
    host = request.args.get("host", "")
    mode = app.config["MODE"]

    # Secure mode
    if mode == "secure":
        if host != "127.0.0.1":
            return {"error": "Unsupported lab input"}, 400

        command = ["ping", "-n", "1", "127.0.0.1"]
        use_shell = False

    # Network demonstration mode
    elif mode == "network":
        if host == "127.0.0.1":
            command = ["ping", "-n", "1", "127.0.0.1"]
            use_shell = False

        elif host == "127.0.0.1 & echo RCE_LAB_PROOF":
            command = "ping -n 1 127.0.0.1 & echo RCE_LAB_PROOF"
            use_shell = True

        else:
            return {"error": "Unsupported lab input"}, 400

    # Existing local demonstration
    else:
        if host not in (
            "127.0.0.1",
            "127.0.0.1 & echo RCE_LAB_PROOF",
            r"127.0.0.1 & type lab_data\confidential.txt"
        ):
            return {"error": "Unsupported lab input"}, 400

        command = f"ping -n 1 {host}"
        use_shell = True

    print(f"Mode: {mode}")
    print(f"Executing: {command}")

    result = subprocess.run(
        command,
        shell=use_shell,
        capture_output=True,
        text=True,
        timeout=5
    )

    return {"output": result.stdout}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run NetDiagnostics."
    )

    parser.add_argument(
        "--mode",
        choices=("local", "secure", "network"),
        default="local"
    )

    args = parser.parse_args()

    app.config["MODE"] = args.mode

    bind_address = (
        "127.0.0.1" if args.mode == "local"
        else "0.0.0.0"
    )

    print(f"Starting NetDiagnostics in {args.mode} mode")

    app.run(
        host=bind_address,
        port=5000,
        debug=False
    )