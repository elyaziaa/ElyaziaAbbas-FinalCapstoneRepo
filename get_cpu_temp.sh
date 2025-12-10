#!/bin/bash
# ========================================
# CPU Temperature Reader (Apple Silicon)
# Requires: Stats.app by exelban
# ========================================

SMC_PATH="/Applications/Stats.app/Contents/Resources/smc"

# Check for Stats.app
if [ ! -f "$SMC_PATH" ]; then
    echo "❌ ERROR: Stats.app not found. Please install it first." >&2
    echo "Download: https://github.com/exelban/stats" >&2
    exit 1
fi

# Sensor keys for Apple Silicon
# These keys may vary by chip model
SENSOR_KEYS="TCMb|TCHP|TCMz"

# Collect temperature readings
temps=()
while IFS= read -r line; do
    if [[ $line =~ \[($SENSOR_KEYS)\][[:space:]]+([0-9]+\.?[0-9]*) ]]; then
        temps+=("${BASH_REMATCH[2]}")
    fi
done < <($SMC_PATH list -t 2>/dev/null | grep -E "\[($SENSOR_KEYS)\]")

# Verify readings
if [ ${#temps[@]} -eq 0 ]; then
    echo "⚠️  Could not read temperature sensors." >&2
    exit 1
fi

# Compute average
total=0
for temp in "${temps[@]}"; do
    total=$(echo "$total + $temp" | bc)
done
avg=$(echo "scale=1; $total / ${#temps[@]}" | bc)

# Output
echo "🌡️  CPU Temperature: $avg °C"
