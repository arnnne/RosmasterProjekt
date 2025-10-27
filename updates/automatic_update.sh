#!/bin/bash

chmod u+x ./updates/check_update.sh
echo "This script will run forever and check for github changes every 5 seconds"

while true
do
    ./updates/check_update.sh
    sleep 5
done