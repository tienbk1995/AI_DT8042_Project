
#!/usr/bin/env bash

cd "$(dirname "$0")" || exit 1

# Detect Python interpreter
PYTHON=()

for candidate in python3 python python3.14.exe py; do
    if command -v "$candidate" >/dev/null 2>&1; then
        if "$candidate" --version >/dev/null 2>&1; then
            PYTHON=("$candidate")
            break
        fi
    fi
done

# Handle Windows Python launcher if needed
if [ "${#PYTHON[@]}" -eq 0 ] && command -v py >/dev/null 2>&1; then
    PYTHON=(py -3)
fi

if [ "${#PYTHON[@]}" -eq 0 ]; then
    echo "ERROR: Python 3 not found."
    exit 1
fi

echo "Using Python: ${PYTHON[*]}"

# Launch Random Agent
echo "Starting Random Agent..."
"${PYTHON[@]}" PokerGame.py Client > random.log 2>&1 &
PID1=$!

# Launch AI Agent
echo "Starting AI Agent..."
"${PYTHON[@]}" PokerGame.py ClientAI > ai.log 2>&1 &
PID2=$!

echo "Both agents launched."
echo "Random PID: $PID1"
echo "AI PID: $PID2"

wait "$PID1"
wait "$PID2"
