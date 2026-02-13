def get_commands():
    commands = []
    try:
        from hitchhiker_plugin_odoo.cli.modules.commands import modules

        commands.append(modules)
    except ImportError:
        pass
    try:
        from hitchhiker_plugin_odoo.cli.odoo.commands import odoo

        commands.append(odoo)
    except ImportError:
        pass
    return commands
