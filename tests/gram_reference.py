#!/usr/bin/env python3
"""Compatibility entry point for the Lingua grammar checks."""

import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from lingua_grammar import ROOT, load_profiles, main, parse_fragment, parse_message


if __name__ == "__main__":
    os.chdir(ROOT)
    sys.exit(main(sys.argv))
