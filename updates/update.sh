#!/bin/bash

# Semaphore file
SEMAPHORE_FILE="/tmp/update_in_progress"

# Check if the semaphore file exists
if [ -f "$SEMAPHORE_FILE" ]; then
    echo "Update already in progress. Exiting script."
    exit 1
fi

# Create the semaphore file
touch "$SEMAPHORE_FILE"

# Variables
SSID="Router SEK Team"
PASSWORD="tplink12"
INTERNET_SSID="SWSGUEST01"
REMOTE_USER="jetson"
REMOTE_HOST="192.168.0.111"
REMOTE_DIR="~/src"
LOCAL_DIR="./src"
SSH_PASSWORD="yahboom"

# Function to reset WiFi connection
reset_wifi() {
    echo "Resetting WiFi connection..."
    nmcli dev wifi connect "$INTERNET_SSID"
    if [ $? -eq 0 ]; then
        echo "Connected to $INTERNET_SSID successfully."
    else
        echo "Failed to connect to $INTERNET_SSID."
    fi
    rm -f "$SEMAPHORE_FILE"
    exit 1
}

# Connect to the WiFi network
nmcli dev wifi connect "$SSID" password "$PASSWORD"

# Check connection status
if [ $? -ne 0 ]; then
    echo "Failed to connect to $SSID."
    reset_wifi
fi

echo "Connected to $SSID successfully."

# Send the entire content of the local dev folder to the remote server using rsync
sshpass -p "$SSH_PASSWORD" rsync -avz --delete "$LOCAL_DIR"/ "$REMOTE_USER@$REMOTE_HOST:$REMOTE_DIR"
if [ $? -eq 0 ]; then
    echo "Files synchronized successfully."
else
    echo "Failed to synchronize files."
    reset_wifi
fi

# Start the script located in dev folder on the remote server
echo "Starting start.sh script..."
sshpass -p "$SSH_PASSWORD" ssh "$REMOTE_USER@$REMOTE_HOST" "cd $REMOTE_DIR && chmod u+x start.sh && ./start.sh"

# Reset WiFi connection
reset_wifi