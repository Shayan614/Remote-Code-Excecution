from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/ping")
def ping():
    host = request.args.get("host", "")

    # Restrict the lab to two predefined test inputs.
    if host not in (
        "127.0.0.1",
        "127.0.0.1 & echo RCE_LAB_PROOF"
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
    app.run(host="127.0.0.1", port=5000)
