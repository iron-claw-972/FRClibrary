#!/bin/bash
# Opens the Markdown viewer for this library. macOS version of restart_web_browser.bat.
# Close the Terminal window, or press Control-C in it, to stop the viewer.
# It never stops other programs: if port 8787 is taken, the viewer uses the next free port.
#
# First time only, allow it to run:  chmod +x start_mac_browser.command
# Then double-click it in Finder, or run:  ./start_mac_browser.command [folder]

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" || exit 1
viewer="agents/scripts/md_viewer.py"

fail() {
    echo "$1"
    read -r -p "Press Return to close. "
    exit 1
}

folder="$here"
if [ -n "$1" ]; then
    folder="$(cd "$1" 2>/dev/null && pwd)" || fail "Folder not found: $1"
fi

[ -f "$here/$viewer" ] || fail "Markdown viewer not found: $here/$viewer"

# On a new Mac, python3 may first ask to install Apple's command line tools.
python3 -c 'import sys; sys.exit(sys.version_info < (3, 8))' 2>/dev/null ||
    fail "Python 3.8 or newer is needed. Install it from https://www.python.org/downloads/ or run: xcode-select --install"

cd "$here" || exit 1
exec python3 "$viewer" --folder "$folder" --open
