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

## 2. Project Structure

The client implementation uses the following files:

```text
PokerClientRandom/
├── Auto_Run.sh
├── Client.py
├── ClientAI.py
├── ClientBase.py
├── PokerGame.py
├── random.log
└── ai.log
```

- `PokerGame.py`: Handles communication with the poker server.
- `Client.py`: Random baseline agent.
- `ClientAI.py`: AI agent implementation.
- `ClientBase.py`: Shared poker constants.
- `Auto_Run.sh`: Launches two independent clients for local testing.

## 3. Start the Poker Server

1. Navigate to the `PokerServerGUI` folder.
2. Launch `PokerServerGui.jar`.
3. Configure the game for at least two players.
4. Start hosting the game.

Make sure the server is running before launching the clients.

## 4. Run Two Clients

Open a Bash terminal in the `PokerClientRandom` directory.

Execute:

```bash
bash Auto_Run.sh
```

The script automatically detects an available Python interpreter and launches:

| Client | Module | Purpose |
|---|---|---|
| Client 1 | `Client` | Random baseline |
| Client 2 | `ClientAI` | AI agent |

Both clients connect to the same poker server using the configured IP address and port.

## 5. Check Execution Logs

The script redirects each client's output into a separate log file:

```text
random.log
ai.log
```

To inspect the logs:

```bash
cat random.log
cat ai.log
```

To monitor output while the clients are running:

```bash
tail -f random.log
```

or:

```bash
tail -f ai.log
```

## 6. Stop the Demo

Use `Ctrl + C` in the terminal running the script to interrupt the clients.

If necessary, stop remaining Python processes manually.

## 7. Troubleshooting

### Python not found

If you see:

```text
Python was not found; run without arguments to install from the Microsoft Store
```

Check that Python is installed and its installation directory is included in your local PATH.

Restart your terminal after changing PATH.

The shared script does not contain any personal Python installation paths.

### Connection refused

Check that:

- The Poker Server GUI is running.
- The server is hosting a game.
- The client's `TCP_IP` and `TCP_PORT` match the server configuration.

### Client module not found

Check that `Client.py`, `ClientAI.py`, and `ClientBase.py` are in the same directory as `PokerGame.py`.

## 8. Testing Notes

Two clients are required for local two-player testing.

The Random agent provides a baseline for evaluating the AI agent.

For tournament participation, run or submit the required AI client according to the tournament instructions. The local testing script is not necessarily the tournament launch procedure.