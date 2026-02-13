import os
import sys

import click
from ox_cloud_sdk import OXCloudClient

from hitchhiker_plugin_ox.cli.context import context
from hitchhiker_plugin_ox.cli.user import user


@click.group()
@click.pass_context
def ox(ctx):
    """OXCloud context and user management."""
    ctx.ensure_object(dict)

    api_url = os.environ.get("OX_API_URL")
    api_user = os.environ.get("OX_API_USER")
    api_password = os.environ.get("OX_API_PASSWORD")

    missing = []
    if not api_url:
        missing.append("OX_API_URL")
    if not api_user:
        missing.append("OX_API_USER")
    if not api_password:
        missing.append("OX_API_PASSWORD")

    if missing:
        click.echo(
            f"Error: Missing required environment variables: {', '.join(missing)}",
            err=True,
        )
        sys.exit(1)

    ctx.obj["ox_client"] = OXCloudClient(api_url, api_user, api_password)


ox.add_command(context)
ox.add_command(user)
