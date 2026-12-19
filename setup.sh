#!/usr/bin/env bash
set -e

# Check if uv is already installed
if command -v uv &> /dev/null; then
    echo "uv is already installed: $(uv --version)"
    exit 0
fi

echo "Installing uv..."

# Official standalone installer for macOS and Linux
# Using curl; if not available, fallback to wget
if command -v curl &> /dev/null; then
    curl -LsSf https://astral.sh/uv/install.sh | sh
elif command -v wget &> /dev/null; then
    wget -qO- https://astral.sh/uv/install.sh | sh
else
    echo "Error: curl or wget is required to install uv."
    exit 1
fi

# The installer usually places uv in ~/.cargo/bin or ~/.local/bin
# Prompt user to restart shell or source profile
echo ""
echo "uv has been installed."
echo "Please restart your terminal or run 'source ~/.bashrc' (or ~/.zshrc) to update your PATH."
echo "You can verify the installation by running: uv --version"

uv sync