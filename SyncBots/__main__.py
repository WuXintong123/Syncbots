from pathlib import Path
import runpy
import sys
root = Path(__file__).resolve().parents[1]
sys.argv = [str(root / "syncbots.py"), "run", *sys.argv[1:]]
runpy.run_path(str(root / "syncbots.py"), run_name="__main__")
