#!/bin/bash
# ======================================================
# Automated Energy Benchmark Runner (Apple Silicon)
# ------------------------------------------------------
# - Works with paths containing spaces (like "Initial ")
# - Uses Stats.app SMC sensors for temperature gating
# - Runs each Python program 10x under powermetrics
# - Logs essential CPU/GPU/Total power data
# - Calculates total energy in Joules per program
# - Outputs clean summary CSV
# ======================================================

SMC_PATH="/Applications/Stats.app/Contents/Resources/smc"

# --- Base directory (with space in folder name) ---
BASE_DIR="/Users/admin/Desktop/Elyazia/testing/METRICS/Initial "
LOG_DIR="${BASE_DIR}/Logs"
CSV_FILE="${BASE_DIR}/summary_initial.csv"
mkdir -p "$LOG_DIR"

# --- Automatically find all Python files in easy & medium copies ---
SEARCH_ROOT="${BASE_DIR}/Programs+SampleRun"

files=()
if [ -d "$SEARCH_ROOT" ]; then
  echo "🔍 Searching for .py files in: $SEARCH_ROOT"
  # Find .py files in “easy copy” or “medium copy” subfolders
  while IFS= read -r -d '' pyfile; do
    files+=("$pyfile")
  done < <(find "$SEARCH_ROOT" -type f -name "*.py" \( -path "*/easy copy/*" -o -path "*/medium copy/*" \) -print0)
else
  echo "⚠️ Directory not found: $SEARCH_ROOT"
fi

echo "📂 Found ${#files[@]} Python files total."
echo "Filename,Avg_CPU_W,Avg_GPU_W,Avg_Total_W,Avg_Energy_J" > "$CSV_FILE"

# --- Temperature control settings ---
TARGET=34
TOLERANCE=2
LOWER=$((TARGET - TOLERANCE))
UPPER=$((TARGET + TOLERANCE))

get_temp() {
  local SENSOR_KEYS="TCMb|TCHP|TCMz"
  local temps=()
  while IFS= read -r line; do
    if [[ $line =~ \[($SENSOR_KEYS)\][[:space:]]+([0-9]+\.?[0-9]*) ]]; then
      temps+=("${BASH_REMATCH[2]}")
    fi
  done < <("$SMC_PATH" list -t 2>/dev/null | grep -E "\[($SENSOR_KEYS)\]")
  [[ ${#temps[@]} -eq 0 ]] && echo 0 && return
  local total=0
  for t in "${temps[@]}"; do total=$(echo "$total + $t" | bc); done
  echo "scale=1; $total / ${#temps[@]}" | bc
}

wait_for_temp() {
  echo "🧊 Waiting for CPU near ${TARGET}°C (${LOWER}-${UPPER})..."
  while true; do
    temp=$(get_temp)
    echo "   Current temp: ${temp}°C"
    if (( $(echo "$temp >= $LOWER && $temp <= $UPPER" | bc -l) )); then
      echo "✅ Temperature OK: ${temp}°C"
      break
    fi
    sleep 10
  done
}

run_energy_test() {
  local file="$1"
  local filename
  filename=$(basename "$file" .py)
  local total_cpu=0 total_gpu=0 total_comb=0 total_energy=0 count=0

  for run in {1..10}; do
    local log_file="${LOG_DIR}/${filename}_run${run}.log"
    echo "🚀 [$run/10] Running: $filename"

    wait_for_temp

    sudo powermetrics \
      --samplers cpu_power,gpu_power,thermal \
      -i 1000 \
      -n 1 \
      --format text \
      | grep -E "CPU Power:|GPU Power:|Combined Power" > "$log_file" &
    pm_pid=$!

    python3 "$file" > /dev/null 2>&1
    wait $pm_pid

    cpu_avg=$(grep "CPU Power:" "$log_file" | awk '{sum+=$3; n++} END {if (n>0) printf "%.3f", sum/n; else print 0}')
    gpu_avg=$(grep "GPU Power:" "$log_file" | awk '{sum+=$3; n++} END {if (n>0) printf "%.3f", sum/n; else print 0}')
    comb_avg=$(grep "Combined Power" "$log_file" | awk '{for(i=1;i<=NF;i++) if ($i ~ /^[0-9]+(\.[0-9]+)?$/) {sum+=$i; n++}} END {if (n>0) printf "%.3f", sum/n; else print 0}')
    energy_j=$(grep "Combined Power" "$log_file" | awk '{for(i=1;i<=NF;i++) if ($i ~ /^[0-9]+(\.[0-9]+)?$/) sum+=$i} END {printf "%.3f", sum}')

    echo "   🔹 CPU=${cpu_avg}W | GPU=${gpu_avg}W | Total=${comb_avg}W | Energy=${energy_j}J"

    total_cpu=$(echo "$total_cpu + $cpu_avg" | bc)
    total_gpu=$(echo "$total_gpu + $gpu_avg" | bc)
    total_comb=$(echo "$total_comb + $comb_avg" | bc)
    total_energy=$(echo "$total_energy + $energy_j" | bc)
    ((count++))

    echo "🧊 Cooling 5s..."
    sleep 5
  done

  avg_cpu=$(echo "scale=3; $total_cpu / $count" | bc)
  avg_gpu=$(echo "scale=3; $total_gpu / $count" | bc)
  avg_comb=$(echo "scale=3; $total_comb / $count" | bc)
  avg_energy=$(echo "scale=3; $total_energy / $count" | bc)

  echo "${filename},${avg_cpu},${avg_gpu},${avg_comb},${avg_energy}" >> "$CSV_FILE"
  echo "✅ Done $filename → CPU=${avg_cpu}W | GPU=${avg_gpu}W | Total=${avg_comb}W | Energy=${avg_energy}J"
}

# --- Main loop ---
for file in "${files[@]}"; do
  if [ -f "$file" ]; then
    run_energy_test "$file"
  else
    echo "⚠️ File not found: $file"
  fi
done

echo "🏁 All done! Summary saved to $CSV_FILE"
