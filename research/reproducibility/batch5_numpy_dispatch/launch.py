from pathlib import Path
import runpy
import sys
from audit_inner import supply_literal_constants

supply_literal_constants()
sys.path.insert(0, str(Path("analysis").resolve()))
sys.argv = ["analysis/thesis_full_geography_ablation.py", "recovered.csv", sys.argv[1]]
runpy.run_path(sys.argv[0],run_name="__main__")
