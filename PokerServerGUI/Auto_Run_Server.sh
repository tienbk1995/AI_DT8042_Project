
#!/bin/bash

# AI DT8042 Poker Project - Launcher

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

SERVER_JAR="$PROJECT_DIR/PokerServerGUI/PokerServerGui.jar"
CLIENT_DIR="$PROJECT_DIR/PokerClientRandom"

echo "=================================="
echo "   AI Poker Project Launcher"
echo "=================================="

# Check Java
if ! command -v java >/dev/null 2>&1; then
    echo "ERROR: Java is not installed."
    exit 1
fi

# Check Python
if ! command -v python3 >/dev/null 2>&1; then
    echo "ERROR: Python3 is not installed."
    exit 1
fi

# Check server
if [ ! -f "$SERVER_JAR" ]; then
    echo "ERROR: Poker Server JAR not found."
    exit 1
fi

echo "[1/3] Starting Poker Server..."

java -jar "$SERVER_JAR" &
SERVER_PID=$!

sleep 3

echo "[2/3] Starting AI Client 1..."

cd "$CLIENT_DIR" || exit 1
python3 PokerGame.py &
CLIENT1_PID=$!

echo "[3/3] Starting AI Client 2..."

python3 PokerGame.py &
CLIENT2_PID=$!

echo ""
echo "=================================="
echo "Poker system launched!"
echo "Server PID: $SERVER_PID"
echo "Client 1 PID: $CLIENT1_PID"
echo "Client 2 PID: $CLIENT2_PID"
echo "=================================="

echo "Press Ctrl+C to stop all processes."

cleanup() {
    echo "Stopping Poker system..."
    kill "$CLIENT1_PID" "$CLIENT2_PID" "$SERVER_PID" 2>/dev/null
    wait
}

trap cleanup INT TERM

wait
