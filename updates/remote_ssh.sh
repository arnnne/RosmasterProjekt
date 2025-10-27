#!/bin/bash

echo "Automatically connecting to SEK Wifi and opening SSH shell..."

# Variables
SSID="Router SEK Team"
PASSWORD="tplink12"
INTERNET_SSID="SWSGUEST01"
REMOTE_USER="jetson"
REMOTE_HOST="192.168.0.111"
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

# Automatically start the SSH session
sshpass -p "$SSH_PASSWORD" ssh "$REMOTE_USER@$REMOTE_HOST"

# Reset WiFi connection after SSH session is closed
reset_wifi