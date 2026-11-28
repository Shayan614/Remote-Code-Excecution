import argparse
from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)
app.config["NETWORK_MODE"] = False


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/ping")
def ping():
    host = request.args.get("host", "")

    if app.config["NETWORK_MODE"]:
        if host != "127.0.0.1":
            return {"error": "Unsupported lab input"}, 400

        result = subprocess.run(
            ["ping", "-n", "1", "127.0.0.1"],
            shell=False,
            capture_output=True,
            text=True,
            timeout=5
        )
        return {"output": result.stdout}

    # Restrict the local lab to predefined test inputs.
    if host not in (
        "127.0.0.1",
        "127.0.0.1 & echo RCE_LAB_PROOF",
        r"127.0.0.1 & type lab_data\confidential.txt"
    ):
        return {"error": "Unsupported lab input"}, 400

    command = f"ping -n 1 {host}"

    print(f"Executing: {command}")

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=5
    )

    return {"output": result.stdout}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run NetDiagnostics.")
    parser.add_argument(
        "--mode",
        choices=("local", "secure", "network"),
        default="local",
        help="local binds to loopback (default); network is an alias for secure LAN mode",
    )
    args = parser.parse_args()

    app.config["NETWORK_MODE"] = args.mode in ("secure", "network")
    bind_address = "0.0.0.0" if app.config["NETWORK_MODE"] else "127.0.0.1"
    app.run(host=bind_address, port=5000, debug=False)
