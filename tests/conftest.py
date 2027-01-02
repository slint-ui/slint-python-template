import os
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest
import slint_testing

PROJECT_DIR = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def app_command() -> list[str]:
    """Installs the application's packages, and returns the command to launch it."""
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    python = subprocess.check_output(
        [
            "uv",
            "run",
            "--group",
            "ui-tests",
            "python",
            "-c",
            "import sys; print(sys.executable)",
        ],
        cwd=PROJECT_DIR,
        env=env,
        text=True,
    ).strip()
    return [python, str(PROJECT_DIR / "main.py")]


@pytest.fixture
def window(app_command: list[str]) -> Iterator[slint_testing.Window]:
    """Launches the application for each test, and closes it afterwards."""
    with slint_testing.Application(app_command) as app:
        window = app.first_window
        assert window is not None
        yield window
