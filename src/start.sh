#!/bin/bash

# gets called from src
touch startfile.txt
echo "Started script" >> startfile.txt

# Copy over the scripts so that the web app also has those py files
cp ./lib/* ./web

# Terminate any existing screen session named 'webserver'
screen -S webserver -X quit

# Start a new screen session named 'webserver' and run the Flask web server
cd web
screen -dmS webserver python3 -m flask run --host 0.0.0.0 --port 5000


# # Terminate any existing screen session named 'pythonscript'
# screen -S pythonscript -X quit

# echo "Starting python script"
# # Start a new screen session named 'pythonscript' and run the script
# cd ../lib
# screen -dmS pythonscript python3 obstacle_avoidance.py

# Terminate any existing screen session named 'pythonscript'
screen -S ffmpeg -X quit

echo "Starting ffmpeg script"
# Start a new screen session named 'pythonscript' and run the script
cd ../
screen -dmS ffmpeg ffmpeg -f v4l2 -i /dev/video0 -c:v libx264 -f hls -hls_time 2 -hls_list_size 10 /home/spe/SEK/src/bin/stream.m3u8 > /home/spe/SEK/src/bin/ffmpeg.log 2>&1
