#!/bin/bash

# YouTube Downloader Installation Script for Ubuntu/Linux

APP_NAME="ytdownloader"
INSTALL_DIR="$HOME/Apps/$APP_NAME"
DESKTOP_FILE="$HOME/.local/share/applications/$APP_NAME.desktop"

echo "Setup initiated..."

# 1. Install System Dependencies
echo "Checking system dependencies..."
sudo apt-get update
sudo apt-get install -y python3-venv python3-pip ffmpeg

# 2. Setup Virtual Environment and Install Python Deps
echo "Setting up Python environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt

# 3. Build with PyInstaller
echo "Building application..."
pip install pyinstaller
pyinstaller ytdownloader.spec

# 4. Install Application
echo "Installing to $INSTALL_DIR..."
mkdir -p "$INSTALL_DIR"
cp -r dist/ytdownloader/* "$INSTALL_DIR/"

# 5. Create Desktop Entry
echo "Creating desktop shortcut..."
cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=YouTube Downloader
Comment=Download YouTube videos and audio
Exec=$INSTALL_DIR/ytdownloader
Icon=$INSTALL_DIR/assets/icon.png
Terminal=false
Categories=Utility;Network;
EOF

chmod +x "$DESKTOP_FILE"

echo "Installation complete!"
echo "You can now find 'YouTube Downloader' in your applications menu."
