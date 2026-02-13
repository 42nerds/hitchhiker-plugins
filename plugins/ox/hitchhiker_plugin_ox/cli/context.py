import json

import click
import yaml
from ox_cloud_sdk.exceptions import OXCloudError, OXConflictError, OXNotFoundError


def _print_json(data):
    click.echo(json.dumps(data, indent=2, ensure_ascii=False))


def _load_theme(theme_path):
    with open(theme_path, "r") as f:
        data = yaml.safe_load(f)
    return data.get("theme", data)


@click.group()
@click.pass_context
def context(ctx):
    """Manage OXCloud contexts."""
    pass


@context.command("list")
@click.pass_context
def context_list(ctx):
    """List all contexts."""
    client = ctx.obj["ox_client"]
    try:
        result = client.contexts.list()
        _print_json(result)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@context.command("create")
@click.argument("name")
@click.option("--max-quota", type=int, default=None, help="Maximum quota in MB.")
@click.option("--admin-login", default=None, help="Admin login name.")
@click.option("--admin-password", default=None, help="Admin password.")
@click.option("--admin-email", default=None, help="Admin email address.")
@click.option("--theme", "theme_path", default=None, type=click.Path(exists=True), help="Path to a YAML theme file.")
@click.option("--max-user", type=int, default=None, help="Maximum number of users.")
@click.pass_context
def context_create(ctx, name, max_quota, admin_login, admin_password, admin_email, theme_path, max_user):
    """Create a new context."""
    client = ctx.obj["ox_client"]

    kwargs = {"name": name}
    if max_quota is not None:
        kwargs["max_quota"] = max_quota
    if admin_login is not None:
        kwargs["admin_login"] = admin_login
    if admin_password is not None:
        kwargs["admin_password"] = admin_password
    if admin_email is not None:
        kwargs["admin_email"] = admin_email
    if theme_path is not None:
        kwargs["theme"] = _load_theme(theme_path)
    if max_user is not None:
        kwargs["max_user"] = max_user

    try:
        result = client.contexts.create(**kwargs)
        _print_json(result)
    except OXConflictError:
        click.echo("Error: Context already exists.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@context.command("get")
@click.argument("name_or_id")
@click.pass_context
def context_get(ctx, name_or_id):
    """Get a context by name or ID."""
    client = ctx.obj["ox_client"]
    try:
        result = client.contexts.get(name_or_id)
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@context.command("update")
@click.argument("name_or_id")
@click.option("--max-quota", type=int, default=None, help="Maximum quota in MB.")
@click.option("--theme", "theme_path", default=None, type=click.Path(exists=True), help="Path to a YAML theme file.")
@click.option("--max-user", type=int, default=None, help="Maximum number of users.")
@click.pass_context
def context_update(ctx, name_or_id, max_quota, theme_path, max_user):
    """Update a context."""
    client = ctx.obj["ox_client"]

    kwargs = {}
    if max_quota is not None:
        kwargs["max_quota"] = max_quota
    if theme_path is not None:
        kwargs["theme"] = _load_theme(theme_path)
    if max_user is not None:
        kwargs["max_user"] = max_user

    try:
        result = client.contexts.update(name_or_id, **kwargs)
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@context.command("delete")
@click.argument("name_or_id")
@click.pass_context
def context_delete(ctx, name_or_id):
    """Delete a context."""
    client = ctx.obj["ox_client"]
    try:
        client.contexts.delete(name_or_id)
        click.echo(f"Context '{name_or_id}' deleted successfully.")
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)
