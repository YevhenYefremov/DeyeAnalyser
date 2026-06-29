from pathlib import Path

BASE_DIR = Path(__file__).parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

CSV_DIR = OUTPUT_DIR / "CSV"
GRAPH_DIR = OUTPUT_DIR / "Graphs"

LOG_DIR = BASE_DIR / "logs"

CURRENT_LIMIT = 13.0
CURRENT_CLIPPING = 12.8

MIN_POWER = 20

GRAPH_DPI = 200
