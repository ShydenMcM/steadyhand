#!/usr/bin/env bash
# A screen with a window manager for the side panel, on CI's Ubuntu runner. The side panel is browser
# UI, opened by a real click on the extension's button (#503): each browser runs in a window on this X
# display, with a window manager as a desktop has, and xdotool clicks what ImageMagick's pictures show.
set -euo pipefail

sudo apt-get install -y -o Acquire::Retries=3 xvfb openbox xdotool imagemagick
export DISPLAY=:99
Xvfb "$DISPLAY" -screen 0 1280x800x24 &
timeout 10 sh -c 'until xdotool getdisplaygeometry; do sleep 0.2; done'
openbox &
echo "DISPLAY=$DISPLAY" >> "$GITHUB_ENV"
