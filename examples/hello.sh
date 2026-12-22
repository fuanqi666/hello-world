#!/usr/bin/env bash
set -euo pipefail

NAME="${1:-World}"
LINE1="Hello, ${NAME}!"
LINE2="Crafted by Gemini (Google Antigravity) ^-^"

WIDTH=${#LINE2}
if (( ${#LINE1} > WIDTH )); then
  WIDTH=${#LINE1}
fi
BORDER="+$(printf '%*s' $((WIDTH + 4)) '' | tr ' ' '-')+"

echo "$BORDER"
printf "|  %-*s  |\n" "$WIDTH" "$LINE1"
printf "|  %-*s  |\n" "$WIDTH" "$LINE2"
echo "$BORDER"
