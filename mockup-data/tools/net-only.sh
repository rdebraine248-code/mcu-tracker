#!/bin/bash
# after a change to the Network's page alone (hub-src.html, no people or ties changed): bakes it and the test build, without the rest of rebuild.sh. The full rebuild is still what goes live
set -e; cd "$(dirname "$0")/.."; export ROOT=$PWD/out/root
(cd network/src/prof && node bake.js 2>&1 | tail -1 && cp ../network-hub.html ../../network-hub.html); cp network/network-hub.html out/root/network.html; cp network/network-hub.html out/mainroot/network.html
python3 build_tb.py "${1:-net}" 2>&1 | grep -iE "error|bytes" || true
