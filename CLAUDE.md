# Hitchhiker Plugins Monorepo

This is the plugin monorepo for the [hitchhiker](https://github.com/42nerds/hitchhiker) CLI tool.

## Structure

```
hitchhiker-plugins/
├── registry.json              # Plugin registry (fetched by `hitchhiker plugin list`)
├── plugins/
│   ├── odoo/                  # hitchhiker-plugin-odoo package
│   │   ├── hitchhiker_plugin_odoo/
│   │   └── setup.py
│   └── ox/                    # hitchhiker-plugin-ox package
│       ├── hitchhiker_plugin_ox/
│       └── setup.py
```

## Plugin Contract

Each plugin is a Python package that:
1. Declares an entry point in group `hitchhiker.plugins`
2. The entry point callable returns a list of Click command groups
3. Hitchhiker core discovers and registers these automatically via `importlib.metadata.entry_points`

Example entry point in setup.py:
```python
entry_points={
    "hitchhiker.plugins": [
        "ox = hitchhiker_plugin_ox:get_commands",
    ]
}
```

## Development

Install a plugin in editable mode:
```bash
pip install -e plugins/ox     # installs hitchhiker-plugin-ox
pip install -e plugins/odoo   # installs hitchhiker-plugin-odoo
```

## Odoo Plugin

Moved from hitchhiker core. Contains:
- `hitchhiker modules` command group (list, graph, generate_addons_path, repo, new)
- `hitchhiker odoo` command group (backup, restore, neutralize, reinit, copy, dependency_graph)
- Library code: odoo module parser, dependency graph generator, backup utilities

Key imports changed from `hitchhiker.odoo.*` to `hitchhiker_plugin_odoo.odoo.*` and
`hitchhiker.tools.backup` to `hitchhiker_plugin_odoo.tools.backup`.
Still imports `hitchhiker.tools.nice_table` and `hitchhiker.release.version.semver` from core.

Extras: `[odoo]`, `[odoo-dev]`, `[copier]` — same as the original hitchhiker extras.

## OX Plugin

Provides `hitchhiker ox context ...` and `hitchhiker ox user ...` commands.
Depends on `ox-cloud-sdk` package (separate repo at `/ox-sdk`).

Auth via environment variables: `OX_API_URL`, `OX_API_USER`, `OX_API_PASSWORD`.
