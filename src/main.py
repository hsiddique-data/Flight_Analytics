import subprocess
import sys
import webbrowser
from pathlib import Path

# ==========================================
# Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

src_folder = project_root / "src"

dashboard = project_root / "insights_charts" / "dashboard.html"

# ==========================================
# Menu
# ==========================================

while True:

    print("\n" + "=" * 55)
    print("         FLIGHT ANALYTICS SYSTEM")
    print("=" * 55)

    print("1. Refresh Live Flight Data")
    print("2. Open Dashboard")
    print("3. Exit")

    print("=" * 55)

    choice = input("Enter Choice : ")

    if choice == "1":

        subprocess.run(
            [sys.executable, str(src_folder / "refresh_data.py")]
        )

    elif choice == "2":

        webbrowser.open(str(dashboard))

    elif choice == "3":

        print("\n👋 Thank You!")
        break

    else:

        print("\n❌ Invalid Choice")