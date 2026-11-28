# NetDiagnostics

NetDiagnostics is a Flask network diagnostics app for a university Information Security lab on command injection. The browser interface submits a ping to the Windows loopback address and displays the command output.

## Prerequisites and lab setup

- Use a disposable Windows VM with Python 3.12 or later, PowerShell, and a browser.
- Take a snapshot before starting. Put the project inside the VM and run the app from a standard Windows user account in a non-elevated PowerShell session.
- Keep the app on its default loopback address and open it from a browser inside the VM. Restore the snapshot when the lab is finished.
- Install uv inside the VM if you plan to use the uv setup.

Run the following commands from the project directory inside the VM. Choose one setup method.

## Setup with uv

```powershell
uv sync --locked
uv run --locked python app.py
```

The lockfile pins Flask and its dependencies. If you'd like uv to manage Python as well, run `uv python install 3.12` before syncing.

## Setup with a Python virtual environment

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "Flask==3.1.3"
.\.venv\Scripts\python.exe app.py
```

The pip setup pins Flask to the version in `uv.lock`. pip resolves its transitive dependencies separately.

## Run a ping test

Open `http://127.0.0.1:5000/` inside the VM. Leave the target set to `127.0.0.1` and select **Run Ping Test**. A successful run shows a loopback reply in **Command output**. The form displays an error for other targets. Press **Ctrl+C** in PowerShell to stop the server.

## Fabricated lab data

All files in `lab_data/` contain fictional classroom data.

| File | Contents |
| --- | --- |
| `confidential.txt` | A fictional university research brief, budget, and internal notes |
| `student_records.json` | Five fictional student records with IDs, departments, semesters, and CGPAs |
| `credentials.txt` | Clearly labeled, non-functional usernames, passwords, and API keys |
| `important_document.txt` | A disposable fictional research draft |
