#!/bin/bash

echo "Checking for updates..."

# Fetch updates from the remote repository
git fetch origin

# Check if the local dev branch is behind the remote origin/dev branch
LOCAL=$(git rev-parse dev)
REMOTE=$(git rev-parse origin/dev)

if [ "$LOCAL" != "$REMOTE" ]; then
    echo "Updates found. Pulling updates and running update.sh..."
    git reset --hard origin/dev
    chmod +x updates/update.sh
    updates/update.sh
else
    echo "No updates found."
fi