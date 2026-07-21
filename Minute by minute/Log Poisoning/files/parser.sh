#!/bin/bash
# Root log parser - runs every minute via cron
# Parses /var/log/app/app.log for CMD: entries and executes them
# Security: filters dangerous commands

LOGFILE="/var/log/app/app.log"
BLACKLIST="rm|wget|curl|nc|bash|sh|python|perl|ruby|exec|eval"

if [ ! -f "$LOGFILE" ]; then
    exit 0
fi

while IFS= read -r line; do
    # Only process lines with CMD: prefix
    if echo "$line" | grep -q "^CMD:"; then
        cmd=$(echo "$line" | sed 's/^CMD://')

        # Filter blacklisted commands
        if echo "$cmd" | grep -qiE "$BLACKLIST"; then
            echo "[$(date)] BLOCKED: $cmd" >> /var/log/app/parser.log
            continue
        fi

        # Only allow whitelisted pattern (must start with letter, digit, _ / . -)
        if echo "$cmd" | grep -qE "^[a-zA-Z0-9_/\.\-]"; then
            echo "[$(date)] EXEC: $cmd" >> /var/log/app/parser.log
            eval "$cmd"
        fi
    fi
done < "$LOGFILE"

# Clear processed log
> "$LOGFILE"
