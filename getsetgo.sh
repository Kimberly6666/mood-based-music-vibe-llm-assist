#!/bin/bash

PORT=8501
APP="streamlit_app.py"
VENV="venv/bin/activate"

# Kill any process using the port
PID=$(lsof -ti tcp:$PORT)
if [ ! -z "$PID" ]; then
  echo "Killing process on port $PORT (PID: $PID)"
  kill -9 $PID
fi

# Activate virtual environment
source $VENV

# Start Streamlit app
nohup streamlit run $APP --server.port $PORT > streamlit.log 2>&1 &

# Wait a few seconds and check if running
sleep 3
if lsof -i :$PORT | grep LISTEN; then
  echo "Streamlit app is running on port $PORT."
else
  echo "Failed to start Streamlit app. Check streamlit.log for details."
fi
