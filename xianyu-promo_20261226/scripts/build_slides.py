import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

MODULES = {
    1: "slide_01",
    2: "slide_02",
    3: "slide_03",
    4: "slide_04",
    5: "slide_05",
    6: "slide_06",
    7: "slide_07",
    8: "slide_08",
    9: "slide_09",
    10: "slide_10",
    11: "slide_11",
    12: "slide_12",
}


def main():
    selected = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else sorted(MODULES)
    for number in selected:
        module_name = MODULES[number]
        try:
            module = importlib.import_module(module_name)
        except ModuleNotFoundError:
            print(f"[skip] {module_name} not found")
            continue
        module.build()
        print(f"[ok] slide {number:02d}")


if __name__ == "__main__":
    main()
