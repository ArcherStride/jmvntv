# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "gpw-dividend-analyzer" / "scripts"
sys.path.insert(0, str(SCRIPTS))
