"""Tests for {{cookiecutter.project_name.title()}} CLI."""

import re

from click.testing import CliRunner
from {{cookiecutter.project_name}}.cli import run


runner = CliRunner()


def test_usage():
    """Test usage."""
    result = runner.invoke(run, [])
    assert result.exit_code == 0
    assert re.match(r"Usage:.*", result.output)


def test_create():
    """Test create without db file set."""
    result = runner.invoke(
        run,
        [
            "--debug",
            "create",
        ],
    )
    assert result.output == "Error: Missing option '--db-file'."
    assert result.exit_code == 2


def test_file_not_found():
    """Test file not found."""
    result = runner.invoke(run, ["missing.json"])
    assert result.exit_code == 2
