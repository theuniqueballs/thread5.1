#!/bin/bash
# Build thread-5.1 upload package: full thread5 working tree + Phase II deliverables + tools
set -euo pipefail

BASE=/home/z/my-project
STAGE="$BASE/staging/thread-5.1"
ZIP="$BASE/download/thread-5.1-upload.zip"

# clean start
rm -rf "$BASE/staging"
mkdir -p "$STAGE"

# 1) full working tree of thread5 (hardlink copy: same fs, fast, no data duplication)
cp -al "$BASE/thread5" "$STAGE/thread5"
# strip VCS internals from the snapshot copy (hardlinks removed, originals untouched)
rm -rf "$STAGE/thread5/.git"

# 2) Phase II deliverables (audit reports II-01..II-10 + audit trio + README)
mkdir -p "$STAGE/phase2-deliverables"
cp -al "$BASE/download/." "$STAGE/phase2-deliverables/"
rm -f "$STAGE/phase2-deliverables/thread-5.1-upload.zip"
rm -f "$STAGE/phase2-deliverables/UPLOAD-INSTRUCTIONS.md"

# 3) tools: audit/conversion scripts
mkdir -p "$STAGE/tools"
cp -al "$BASE/scripts/." "$STAGE/tools/"

# 4) instructions at package root
cp "$BASE/download/UPLOAD-INSTRUCTIONS.md" "$STAGE/UPLOAD-INSTRUCTIONS.md"

# 5) pack
rm -f "$ZIP"
( cd "$BASE/staging" && zip -r -q "$ZIP" thread-5.1 )

# 6) cleanup staging (hardlink entries only; originals untouched)
rm -rf "$BASE/staging"

echo "=== DONE ==="
ls -lh "$ZIP"
unzip -l "$ZIP" | tail -3
