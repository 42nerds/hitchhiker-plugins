"""Placeholder tests for hitchhiker-plugin-odoo.

These tests verify basic importability without requiring the full
hitchhiker core or Odoo dependencies to be installed.
"""


def test_plugin_package_importable():
    """Verify the top-level package can be imported."""
    import hitchhiker_plugin_odoo  # noqa: F401


def test_get_commands_callable():
    """Verify get_commands returns a list (may be empty if deps missing)."""
    from hitchhiker_plugin_odoo import get_commands

    result = get_commands()
    assert isinstance(result, list)
