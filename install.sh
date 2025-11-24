#!/bin/bash
# Vibe Coding Toolbox - Installation Script

set -e

echo "🚀 Vibe Coding Toolbox Installation"
echo ""

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Make scripts executable
echo "Making scripts executable..."
chmod +x "$SCRIPT_DIR/vibe"
chmod +x "$SCRIPT_DIR/tools/scaffold/scaffold.py"
chmod +x "$SCRIPT_DIR/tools/generate/generate.py"
chmod +x "$SCRIPT_DIR/tools/init/init.sh"
chmod +x "$SCRIPT_DIR/tools/dev/dev-server.py"
chmod +x "$SCRIPT_DIR/tools/build/build.sh"
chmod +x "$SCRIPT_DIR/tools/deploy/deploy.sh"

echo "✓ Scripts are now executable"
echo ""

# Optional: Add to PATH
echo "To use 'vibe' command from anywhere, add this to your shell profile:"
echo ""
echo "  export PATH=\"\$PATH:$SCRIPT_DIR\""
echo ""
echo "For bash: Add to ~/.bashrc or ~/.bash_profile"
echo "For zsh:  Add to ~/.zshrc"
echo ""

# Check dependencies
echo "Checking dependencies..."

if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✓ $PYTHON_VERSION"
else
    echo "⚠ Python 3 not found (required for Python tools)"
fi

if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "✓ Node.js $NODE_VERSION"
else
    echo "ℹ Node.js not found (optional, needed for Node.js projects)"
fi

if command -v docker &> /dev/null; then
    DOCKER_VERSION=$(docker --version)
    echo "✓ $DOCKER_VERSION"
else
    echo "ℹ Docker not found (optional, needed for containerization)"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "Quick start:"
echo "  $SCRIPT_DIR/vibe scaffold web my-app"
echo "  $SCRIPT_DIR/vibe --help"
echo ""
echo "Or add to PATH and use:"
echo "  vibe scaffold web my-app"
echo ""
