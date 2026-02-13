"""Placeholder tests for hitchhiker-plugin-ox.

These verify basic module-level structure. The actual CLI commands
require ox-cloud-sdk which may not be available in CI, so we test
at the boundary.
"""

import importlib


def test_plugin_package_exists():
    """Verify the package is importable."""
    mod = importlib.import_module("hitchhiker_plugin_ox")
    assert hasattr(mod, "get_commands")
