#!/usr/bin/env python3
"""Scope temporary paths to one foreground command, not to an entire session."""

import os
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory


def main(argv):
    if not argv or argv[0] != "--" or len(argv) == 1:
        print("usage: with_scratch.py -- <command> [args ...]", file=sys.stderr)
        return 2

    with TemporaryDirectory(prefix="codex-task-") as scratch:
        env = dict(os.environ, CODEX_TASK_TMP=scratch, TMPDIR=scratch, TMP=scratch, TEMP=scratch)
        try:
            result = subprocess.run(argv[1:], env=env, check=False)
        except FileNotFoundError as exc:
            print(exc, file=sys.stderr)
            return 127
        return result.returncode if result.returncode >= 0 else 128 - result.returncode


def stop_on_term(signum, _frame):
    # Let subprocess.run stop its direct child and unwind the scratch scope.
    raise SystemExit(128 + signum)


if __name__ == "__main__":
    if os.name == "posix":
        signal.signal(signal.SIGTERM, stop_on_term)
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        sys.exit(130)
