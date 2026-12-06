import subprocess
import sys
from pathlib import Path

# ==========================================
# Project Root
# ==========================================

project_root = Path(__file__).resolve().parent.parent
src_folder = project_root / "src"

# ==========================================
# Function
# ==========================================

def run_script(script_name):

    script_path = src_folder / script_name

    print("\n" + "=" * 50)
    print(f"Running : {script_name}")
    print("=" * 50)

    result = subprocess.run(
        [sys.executable, str(script_path)]
    )

    if result.returncode != 0:

        print(f"\n❌ Error while running {script_name}")
        sys.exit()

# ==========================================
# MAIN
# ==========================================

print("=" * 60)
print("        FLIGHT ANALYTICS LIVE REFRESH")
print("=" * 60)

run_script("extract.py")

run_script("transform.py")

run_script("load.py")

run_script("visualization.py")

run_script("dashboard.py")

print("\n" + "=" * 60)
print("🎉 EVERYTHING UPDATED SUCCESSFULLY!")
print("=" * 60)