#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Tests for `{{ cookiecutter.project_name }}` package."""

import pytest

import {{ cookiecutter.project_name }}


def test_version() -> None:
    assert {{ cookiecutter.project_name }}.__version__.count(".") == 2
