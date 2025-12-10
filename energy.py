











































import os
import sys
import time
import json
import openai
import inspect
import platform
import resource
import subprocess
import importlib.util
import shlex
import random
import timeit
import statistics
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI


# ========== USER CONFIG ==========
dotenv_path = Path("/Users/admin/Desktop/Elyazia/testing/.env")
sys.setrecursionlimit(2000)

# macOS memory limit not supported
if platform.system() != "Darwin":
    try:
        resource.setrlimit(resource.RLIMIT_AS, (2 * 10**9, 2 * 10**9))
    except (ValueError, OSError):
        pass
else:
    print("⚠️  Skipping memory limit — macOS does not support RLIMIT_AS.")

if not dotenv_path.exists():
    raise FileNotFoundError(f"❌ .env file not found at {dotenv_path}")
load_dotenv(dotenv_path)

openai.api_key = os.getenv("OPENAI_API_KEY")
if not openai.api_key:
    raise ValueError("❌ OPENAI_API_KEY not found in .env file!")

print("🔑 API key loaded successfully from .env")

ROOT_DIRS = [
    Path("/Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/easy"),
    Path("/Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/medium")
]
OUTPUT_ROOT = Path("/Users/admin/Desktop/Elyazia/testing/EE2/measurements_powermetrics")
RUNS_PER_FILE = 10
# =================================


def extract_function_info(solution_path):
    """Import file dynamically and get method name + params."""
    spec = importlib.util.spec_from_file_location("solution_module", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "Solution"):
        return None, None
    sol = module.Solution()
    methods = [m for m in dir(sol) if not m.startswith("__")]
    if not methods:
        return None, None
    method_name = methods[0]
    func = getattr(sol, method_name)
    params = list(inspect.signature(func).parameters.keys())
    return method_name, params




def ask_gpt_for_inputs(solution_code, method_name, params):
    """
    Generate 3 tiered test cases: simple, medium, hard.
    Each tier defines the parameters required for the given function.
    """
    prompt = f"""
You are given this Python LeetCode-style solution:

```python
{solution_code}
```

Generate 3 Python test inputs for the function {method_name}:

SIMPLE — very small input (runs <0.1s)
MEDIUM — moderate input (~0.3–0.7s)
HARD — large input (~1s, no exponential blowup)

Each test input must:
- Define all parameters ({', '.join(params)}) using valid Python.
- Use realistic values, not random nonsense.
- Avoid excessive recursion or O(n³) scaling.

Output ONLY Python code (no markdown, no commentary).
Use ### SIMPLE, ### MEDIUM, and ### HARD as headers to separate them.
"""

    try:
        client = OpenAI(api_key=openai.api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            timeout=45
        )
        content = response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ GPT failed to generate inputs: {e}")
        return {"simple": "", "medium": "", "hard": ""}

    # --- Split into three difficulty tiers ---
    tiers = {"simple": "", "medium": "", "hard": ""}
    current = None
    for line in content.splitlines():
        if "SIMPLE" in line.upper():
            current = "simple"
        elif "MEDIUM" in line.upper():
            current = "medium"
        elif "HARD" in line.upper():
            current = "hard"
        elif current:
            tiers[current] += line + "\n"

    for key, val in tiers.items():
        tiers[key] = val.strip()
    return tiers


def calibrate_input(solution_path, input_gen_code, method_name, params, max_seconds=0.8):
    """Finds safe input size for ≈0.3–0.8 s runtime."""
    test_code_template = f"""import importlib.util, timeit
spec = importlib.util.spec_from_file_location("solution_module", r"{solution_path}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
sol = module.Solution()
{{input_code}}
execution_time = timeit.timeit(lambda: sol.{method_name}({', '.join(params)}), number=500) / 500
print(execution_time)
"""

    size = 1000
    last_safe = size

    while size <= 10**6:
        temp_code = input_gen_code.replace("SIZE_PLACEHOLDER", str(size))
        temp_file = Path("/tmp/calib.py")
        temp_file.write_text(test_code_template.format(input_code=temp_code))
    
        try:
            result = subprocess.run(
                ["python3", str(temp_file)],
                capture_output=True,
                text=True,
                timeout=20
            )
        except subprocess.TimeoutExpired:
            print(f"⏱️ Timeout: {solution_path.name} exceeded 20s, skipping calibration step.")
            continue
    
        try:
            t = float(result.stdout.strip().splitlines()[-1])
        except Exception:
            break
    
        if t > max_seconds:
            return last_safe
    
        last_safe = size
        size *= 2

    return last_safe

def run_energy_measurement(solution_path, inputs_dict, method_name, params, out_dir):
    """
    Measures runtime, CPU power, and thermal pressure for each difficulty.
    Ensures consistent CPU conditions and parses Apple Silicon powermetrics output.
    Computes energy consumption = Power (W) × Time (s).
    """
    POWERMETRICS_CMD = "sudo -n powermetrics --samplers cpu_power,thermal -i 10 -n 200"

    def get_current_temp():
        """Check current thermal pressure or approximate temperature status."""
        check_file = out_dir / "temp_check.txt"
        subprocess.run(
            shlex.split("sudo -n powermetrics --samplers thermal -i 100 -n 10"),
            stdout=open(check_file, "w"),
            stderr=subprocess.DEVNULL
        )
        with open(check_file, "r") as f:
            for line in f:
                if "Thermal pressure" in line and "Current pressure level" in line:
                    level = line.split(":")[-1].strip()
                    return level
        return "Nominal"

    # Store per-tier summary data for combined report
    tier_results = {}

    for difficulty, input_code in inputs_dict.items():
        if not input_code.strip():
            print(f"⚠️ Skipping {difficulty.upper()} (no input generated)")
            continue

        print(f"\n🎯 Testing {difficulty.upper()} input for {solution_path.name}")

        # 🧊 Wait until CPU thermal pressure is nominal
        while True:
            current_status = get_current_temp()
            if current_status.lower() != "nominal":
                print(f"🌡️ Thermal pressure high ({current_status}). Waiting to stabilize...")
                time.sleep(10)
            else:
                print(f"✅ CPU thermal status stable: {current_status} — proceeding.")
                break

        runner_file = out_dir / f"runner_{difficulty}.py"
        time_results, cpu_power_results, energy_results, thermal_pressures = [], [], [], []

        for i in range(1, RUNS_PER_FILE + 1):
            print(f"⚙️ Run {i}/{RUNS_PER_FILE} → {solution_path.name} ({difficulty})")

            # --- Build temporary runner file ---
            runner_code = f"""import importlib.util, timeit
spec = importlib.util.spec_from_file_location("solution_module", r"{solution_path}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
sol = module.Solution()
{input_code}

# ✅ Run the function multiple times to get measurable timing
# Simple → 5000×, Medium → 1000×, Hard → 200×
repeat_count = 5000 if "{difficulty}" == "simple" else (1000 if "{difficulty}" == "medium" else 200)

execution_time = timeit.timeit(
    lambda: sol.{method_name}({', '.join(params)}),
    number=repeat_count
) / repeat_count

print(execution_time)
"""

            runner_file.write_text(runner_code)
            log_file = out_dir / f"{difficulty}_run_{i}.txt"

            # --- Start powermetrics ---
            power_proc = subprocess.Popen(
                shlex.split(POWERMETRICS_CMD),
                stdout=open(log_file, "w"),
                stderr=subprocess.DEVNULL
            )
            time.sleep(1.0)

            start_time = time.perf_counter()
            try:
                result = subprocess.run(
                    ["python3", str(runner_file)],
                    capture_output=True,
                    text=True,
                    timeout=90
                )
            except subprocess.TimeoutExpired:
                print(f"⏱️ Timeout: {solution_path.name} ({difficulty}) exceeded 90s.")
                subprocess.run("sudo -n pkill powermetrics 2>/dev/null", shell=True)
                continue
            finally:
                end_time = time.perf_counter()
                time.sleep(1.0)
                subprocess.run("sudo -n pkill powermetrics 2>/dev/null", shell=True)

            wall_time = round(end_time - start_time, 6)
            try:
                exec_time = float(result.stdout.strip().splitlines()[-1])
            except Exception:
                exec_time = wall_time
            time_results.append(exec_time)

            # --- Parse powermetrics output ---
            cpu_powers = []
            thermal_pressure = "Unknown"
            with open(log_file, "r") as f:
                for line in f:
                    if "CPU Power" in line or "CPU Average Power" in line:
                        try:
                            val_mw = float(''.join(c for c in line if c.isdigit() or c == '.'))
                            val_w = round(val_mw / 1000, 3)
                            cpu_powers.append(val_w)
                        except:
                            pass
                    elif "Thermal pressure" in line and "Current pressure level" in line:
                        thermal_pressure = line.split(":")[-1].strip()

            avg_cpu_power = round(sum(cpu_powers) / len(cpu_powers), 3) if cpu_powers else 0
            energy_joules = round(avg_cpu_power * exec_time, 6)

            cpu_power_results.append(avg_cpu_power)
            energy_results.append(energy_joules)
            thermal_pressures.append(thermal_pressure)

            print(f"🕓 Run Time: {exec_time:.4f}s | CPU Power: {avg_cpu_power}W | "
                  f"Energy: {energy_joules}J | Thermal Pressure: {thermal_pressure}")

        # --- Compute averages for this tier ---
        avg_time = round(statistics.mean(time_results), 6) if time_results else 0
        avg_cpu_power = round(statistics.mean(cpu_power_results), 3) if cpu_power_results else 0
        avg_energy = round(avg_cpu_power * avg_time, 6)
        avg_thermal = statistics.mode(thermal_pressures) if thermal_pressures else "Nominal"

        # Store for combined summary
        tier_results[difficulty] = (avg_time, avg_cpu_power, avg_energy)

        print(f"\n📊 Summary for {difficulty.upper()}: "
              f"Avg Time = {avg_time}s | Avg Power = {avg_cpu_power}W | "
              f"Avg Energy = {avg_energy}J | Thermal = {avg_thermal}")

        # --- Save tier summary file ---
        summary_file = out_dir / f"{difficulty}_summary.txt"
        with open(summary_file, "w") as f:
            f.write(f"Difficulty: {difficulty}\n")
            f.write(f"Average Execution Time: {avg_time} sec\n")
            f.write(f"Average CPU Power: {avg_cpu_power} W\n")
            f.write(f"Average Energy Consumption: {avg_energy} J\n")
            f.write(f"Average Thermal Pressure: {avg_thermal}\n\n")
            f.write(f"Individual Runtimes: {time_results}\n")
            f.write(f"Individual CPU Power: {cpu_power_results}\n")
            f.write(f"Individual Energy (J): {energy_results}\n")
            f.write(f"Thermal Pressure per Run: {thermal_pressures}\n")

        time.sleep(2)
        runner_file.unlink(missing_ok=True)

    # --- Write one final combined summary for all tiers ---
    combined_summary = out_dir / "final_report.txt"
    with open(combined_summary, "w") as f:
        f.write(f"🔹 Combined Report for {solution_path.name}\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        for diff, vals in tier_results.items():
            f.write(f"{diff.capitalize()} → Time={vals[0]}s | Power={vals[1]}W | Energy={vals[2]}J\n")
        if tier_results:
            mean_energy = round(statistics.mean(v[2] for v in tier_results.values()), 6)
            f.write(f"\nOverall Mean Energy: {mean_energy} J\n")
        f.write("✅ All difficulty summaries aggregated successfully.\n")

    print(f"🧾 Final combined summary saved → {combined_summary}")

def main():
    """Main control loop for full automation with structured folders."""
    for difficulty_dir in ROOT_DIRS:
        for problem_dir in difficulty_dir.iterdir():
            if not problem_dir.is_dir():
                continue

            for model_dir in problem_dir.iterdir():
                if not model_dir.is_dir():
                    continue

                for file in model_dir.glob("*.py"):
                    print(f"\n📄 Processing: {file}")
                    method_name, params = extract_function_info(file)
                    if not method_name:
                        print("❌ Skipped (no Solution class or method).")
                        continue

                    code = Path(file).read_text()
                    try:
                        # === Generate 3-tier GPT inputs ===
                        inputs_dict = ask_gpt_for_inputs(code, method_name, params)
                        for level, val in inputs_dict.items():
                            preview = val[:80].replace("\n", " ")
                            print(f"📝 {level.capitalize()} input preview: {preview}...")
                    except Exception as e:
                        print(f"⚠️ GPT generation failed: {e}")
                        continue

                    # --- Create organized output structure ---
                    problem_name = problem_dir.name
                    model_name = model_dir.name
                    out_dir = OUTPUT_ROOT / difficulty_dir.name / problem_name / model_name
                    input_dir = out_dir / "inputs"
                    logs_dir = out_dir / "logs"
                    input_dir.mkdir(parents=True, exist_ok=True)
                    logs_dir.mkdir(parents=True, exist_ok=True)

                    # --- Save generated input scripts neatly ---
                    for level, code_snippet in inputs_dict.items():
                        if code_snippet.strip():
                            (input_dir / f"generated_input_{level}.py").write_text(code_snippet)

                    # --- Run measurement phase ---
                    run_energy_measurement(file, inputs_dict, method_name, params, out_dir)

                    # --- Save metadata JSON summary ---
                    summary = {
                        "file": str(file),
                        "difficulty": difficulty_dir.name,
                        "problem": problem_name,
                        "model": model_name,
                        "method": method_name,
                        "params": params,
                        "timestamp": datetime.now().isoformat()
                    }
                    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))

    print("\n✅ All measurements completed successfully! Organized reports ready.")

if __name__ == "__main__":
    main()