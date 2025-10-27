# Variables
$SSID = "Router SEK Team"
$INTERNET_SSID = "SWSGUEST01"
$REMOTE_USER = "jetson"
$REMOTE_HOST = "192.168.0.111"
$SSH_PASSWORD = "yahboom"

# Function to reset WiFi connection
function Reset-Wifi {
    Write-Output "Resetting WiFi connection..."
    netsh wlan disconnect
    Start-Sleep -Seconds 5  # Wait for the disconnection to complete
    netsh wlan connect name=$INTERNET_SSID
    Start-Sleep -Seconds 10  # Wait for the connection to establish
    if ($?) {
        Write-Output "Connected to $INTERNET_SSID successfully."
    } else {
        Write-Output "Failed to connect to $INTERNET_SSID."
    }
    exit 1
}

# Add WiFi profiles
netsh wlan add profile filename=".\updates\configs\Router_SEK_Team.xml"
netsh wlan add profile filename=".\updates\configs\SWSGUEST01.xml"

# Disconnect from the current WiFi network
netsh wlan disconnect
Start-Sleep -Seconds 5  # Wait for the disconnection to complete

# Connect to the WiFi network
netsh wlan connect name=$SSID
Start-Sleep -Seconds 10  # Wait for the connection to establish

# Check connection status
$connectionStatus = netsh wlan show interfaces | Select-String -Pattern $SSID
if (-not $connectionStatus) {
    Write-Output "Failed to connect to $SSID."
    Reset-Wifi
}

Write-Output "Connected to $SSID successfully."

# Automatically start the SSH session
Start-Process -NoNewWindow -Wait -FilePath "sshpass" -ArgumentList "-p $SSH_PASSWORD ssh $REMOTE_USER@$REMOTE_HOST"

# Reset WiFi connection after SSH session is closed
Reset-Wifi