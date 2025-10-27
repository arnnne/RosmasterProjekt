import asyncio
import websockets
import subprocess

async def video_stream(websocket, path):
    # Starte den FFmpeg-Prozess und leite die Daten zum WebSocket weiter
    
    params = ["ffmpeg", "-f", "v4l2", "-i", "/dev/video0", "-c:v", "copy", "-f", "mpegts", "pipe:1"] # Wenn "-c:v copy" nicht funktioniert, dann probiere "-c:v libx264" für den H.264-Codec

    ffmpeg_process = subprocess.Popen(params, stdout=subprocess.PIPE)

    # Übertrage die FFmpeg-Ausgabe an den WebSocket

    try:
        while True:
            data = ffmpeg_process.stdout.read(1024) # 1024 = 2**10
            if not data:
                break
            await websocket.send(data)
    finally:
        ffmpeg_process.kill()

# WebSocket-Server starten

start_server = websockets.serve(video_stream, "192.168.0.111", 5004)

asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()
