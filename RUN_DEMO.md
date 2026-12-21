# How to Run the AI Poker Demo

## 1. Prerequisites

Make sure you have installed:

- Java (JDK or JRE)
- Python 3
- Original Poker Server package (`PokerProject.zip`)

## 2. Project Structure

```text
AI_Poker/
│
├── PokerServerGUI/
│   └── PokerServerGui.jar
│
└── PokerClientRandom/
    ├── Poker.py
    ├── Client.py
    └── ClientBase.py
```

## 3. Start the Poker Server

Open a terminal and navigate to the server directory:

```powershell
cd PokerServerGUI
```

Start the server:

```powershell
java -jar PokerServerGui.jar
```

Configure the game in the GUI.

Make sure the server port matches the client configuration (default: 5000).

Start hosting the game.

## 4. Start Python Client 1

Open a second terminal:

```powershell
cd PokerClientRandom
python PokerGame.py Client
```

## 5. Start Python Client 2

Open a third terminal in the same project directory:

```powershell
cd PokerClientRandom
python PokerGame.py ClientAI
```

Both clients can run from the same codebase. No separate Client2.py is required.

**Note:** The current implementation uses the same player name (`Random`) for both instances. Different player names should be configured before running multiple instances.

## 6. Observe the Game

Once both clients connect, the poker game should start.

You can observe:

- Card distribution
- Betting decisions
- Card exchanges
- Showdown
- Game results

The server GUI displays the game, while the Python terminals display client activity.

## 7. Troubleshooting

### Error: Unable to access jarfile PokerServerGui.jar

Check your current directory:

```powershell
pwd
dir
```

Make sure `PokerServerGui.jar` exists in the current directory.

### Error: Connection refused

Check that:

- The poker server is running.
- The server is hosting a game.
- The client IP and port match the server configuration.

### Error: Python module not found

Make sure all required Python files are in the same directory and that you are running the client from that directory.

---

**Important:** Start the server first, followed by the Python clients. At least two clients must connect for a two-player game.