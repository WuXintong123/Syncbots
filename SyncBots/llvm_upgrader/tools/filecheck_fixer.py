"""Deterministic FileCheck auto-fixer.

When a lit test fails due to FileCheck mismatches (e.g. formatting changes
in MLIR pretty-printer output), this module can automatically update the
CHECK lines to match the actual tool output — without invoking an LLM.

Strategy:
1. Parse the test error log to extract failing test files and their RUN lines.
2. Re-execute each RUN pipeline, capturing actual output.
3. Diff the CHECK lines against actual output.
4. If the diff is purely cosmetic (whitespace, prefix changes, constant
   formatting), apply the fix directly.
"""

from __future__ import annotations

import logging
import os
import re
import subprocess
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)
