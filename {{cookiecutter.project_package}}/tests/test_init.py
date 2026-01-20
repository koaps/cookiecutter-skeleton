"""Tests for {{cookiecutter.project_name.title()}} package."""

import pytest

import {{cookiecutter.project_name}}


def test_version() -> None:
    assert {{cookiecutter.project_name}}.__version__.count(".") == 2
