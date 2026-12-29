#!/bin/bash
# Script to build EXE from Python game

echo "🎮 Building CYBER ASSAULT to EXE..."
echo ""

# Install PyInstaller if not installed
echo "📦 Installing PyInstaller..."
pip3 install --user pyinstaller

echo ""
echo "🔨 Building executable..."
echo ""

# Build with PyInstaller
pyinstaller --onefile \
    --windowed \
    --name="CyberAssault" \
    --icon=NONE \
    --add-data="/usr/local/lib/python3.*/dist-packages/pygame:pygame" \
    advanced_game.py

echo ""
echo "✅ Build complete!"
echo ""
echo "📁 Your EXE file is in: dist/CyberAssault"
echo ""
echo "To run it: ./dist/CyberAssault"
