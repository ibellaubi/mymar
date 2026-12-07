#!/bin/sh
set -eu
mkdir -p public/photos
cp index.html manifest.webmanifest sw.js icon.png icon-192.png icon-512.png public/
cp photos/index.html public/photos/
