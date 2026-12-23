# Running the AI Poker Demo

## 1. Prerequisites

Before running the demo, make sure you have:

- Python 3 installed.
- Java installed (to run the Poker Server GUI).
- The project repository cloned locally.
- The Poker Server GUI available in `PokerServerGUI/`.

Python must be accessible from your terminal through `python3`, `python`, `python3.14.exe`, or `py`.

Check your installation:

```bash
python --version
```

or:

```bash
python3 --version
```

Check Java:

```bash
java -version
```

## 2. Project Structure

The relevant project structure is:

```text
AI_DT8042_Project/
├── PokerClientRandom/
│   ├── Auto_Run_Client.sh
│   ├── Client.py
│   ├── ClientAI.py
│   ├── ClientBase.py
│   ├── PokerGame.py
│   ├── random.log
│   └── ai.log
│
└── PokerServerGUI/
    ├── Auto_Run_Server.sh
    ├── PokerServerGui.jar
    └── lib/
```

The main files are:

- `PokerServerGui.jar`: Runs the poker server.
- `Auto_Run_Server.sh`: Optional launcher for the server.
- `PokerGame.py`: Handles communication between a client and the server.
- `Client.py`: Random baseline agent and its connection settings.
- `ClientAI.py`: AI agent and its connection settings.
- `ClientBase.py`: Shared poker constants.
- `Auto_Run_Client.sh`: Launches the two clients for local testing.

## 3. Configure the Client Port

The server output indicates that it listens on port **5000**. Both clients must use the same port.

In `PokerClientRandom/Client.py`, set:

```python
TCP_IP = '127.0.0.1'
TCP_PORT = 5000
BUFFER_SIZE = 1024
```

Check `ClientAI.py` as well. If it defines its own `TCP_IP` and `TCP_PORT`, use the same values:

```python
TCP_IP = '127.0.0.1'
TCP_PORT = 5000
```

Use `127.0.0.1` when the server and clients are running on the same computer. Do not use `0.0.0.0` as the client destination address; that is a server-side bind address.

If the server is configured to use a different port, use that actual listening port in both clients instead.

## 4. Start the Poker Server

Open a Bash terminal in the project root and run:

```bash
cd PokerServerGUI
java -jar PokerServerGui.jar
```

Alternatively, if you have configured the server launcher, run it from `PokerServerGUI`:

```bash
./Auto_Run_Server.sh
```

On Windows PowerShell, you can start the server manually with:

```powershell
cd PokerServerGUI
java -jar PokerServerGui.jar
```

Wait until the server reports that it has started and is awaiting players before launching the clients.

### Verify the listening port (Windows)

Open another PowerShell terminal while the server is running:

```powershell
netstat -ano | findstr :5000
```

Look for a `LISTENING` entry. If nothing is listening on port 2000, check the server's actual configured port and update both clients to match.

### Note about the public IP warning

The server may print an HTTP 403 error while trying to retrieve the public IP address from `whatismyip.org`. If it subsequently reports `Poker server started` and shows its local listening address, this warning does not by itself mean that local hosting failed. For local testing, the clients should connect to `127.0.0.1`.

## 5. After the server GUI is launched

Start the poker server and configure the necessary parameters before starting off the Client's side

## 6. Run Two Clients (more clients can be added in the future, requiring the script to be adapted)

Keep the server running. Open a **separate Bash terminal** in `PokerClientRandom`:

```bash
cd PokerClientRandom
bash Auto_Run.sh
```

The script automatically detects an available Python interpreter and launches:

| Client | Module | Purpose |
|---|---|---|
| Client 1 | `Client` | Random baseline |
| Client 2 | `ClientAI` | AI agent |

Both clients connect to the same server using the IP address and port configured in their Python client modules.

Make sure the two agents use distinct player names.

## 7. Check Execution Logs

The client launcher redirects each client's output into a separate log file:

```text
random.log
ai.log
.....(logs for other clients added in the future)
```

Inspect the logs:

```bash
cat random.log
cat ai.log
```

Monitor a log while the client is running:

```bash
tail -f random.log
```

or:

```bash
tail -f ai.log
```

The server output is shown in the server terminal. If you launch it with `Auto_Run_Server.sh`, check `server.log` if that script redirects server output there.

## 8. Stop the Demo

- Stop the client launcher with `Ctrl + C`.
- Stop the server separately with `Ctrl + C` in its terminal.
- If a process remains running, stop that process using your operating system's process manager.

## 9. Troubleshooting

### Python not found

If you see:

```text
Python was not found; run without arguments to install from the Microsoft Store
```

Check that Python is installed and its installation directory is included in your local PATH. Restart your terminal after changing PATH.

The shared script should not contain personal Python installation paths.

### Connection refused

Check that:

- The Poker Server is running and listening.
- The server has finished starting before the clients are launched.
- The server's listening port matches `TCP_PORT` in **both** `Client.py` and `ClientAI.py`.
- For local testing, `TCP_IP` is `127.0.0.1`.
- The two clients are not trying to connect to a different host or port.

On Windows, verify the port with:

```powershell
netstat -ano | findstr :5000
```

Replace `5000` with the actual server port if it is different.

### Client module not found

Check that `Client.py`, `ClientAI.py`, and `ClientBase.py` are in the same directory as `PokerGame.py`, and run `Auto_Run.sh` from the `PokerClientRandom` directory.

### Public IP lookup returns HTTP 403

This is a failed external public-IP lookup. It is separate from the local client connection. If the server still reports that it started and is listening locally, continue with the local port and connection checks above.

## 9. Testing Notes

- Start the server before starting the clients.
- Two clients are required for local two-player testing.
- The Random agent provides a baseline for evaluating the AI agent.
- For tournament participation, follow the tournament's required launch procedure. The local testing script is not necessarily the tournament launch procedure.
