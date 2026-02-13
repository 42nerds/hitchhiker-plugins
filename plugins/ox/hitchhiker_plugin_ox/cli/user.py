import json
import secrets
import string

import click
from ox_cloud_sdk.exceptions import OXCloudError, OXConflictError, OXNotFoundError

PASSWORD_ALPHABET = string.ascii_letters + string.digits + "&()+,-./:;?[]_"
PASSWORD_LENGTH = 14

MX_RECORDS = """\
MX records:
mx001.cloudeu.xion.oxcs.net.
mx002.cloudeu.xion.oxcs.net.
mx003.cloudeu.xion.oxcs.net.
mx004.cloudeu.xion.oxcs.net.

SPF record:
v=spf1 include:spf.cloudeu.xion.oxcs.net ~all"""


def _print_json(data):
    click.echo(json.dumps(data, indent=2, ensure_ascii=False))


def _generate_password():
    return "".join(secrets.choice(PASSWORD_ALPHABET) for _ in range(PASSWORD_LENGTH))


@click.group()
@click.pass_context
def user(ctx):
    """Manage OXCloud users."""
    pass


@user.command("list")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--pattern", default=None, help="Search pattern.")
@click.option("--includeguests", is_flag=True, default=False, help="Include guest users.")
@click.option("--includeid", is_flag=True, default=False, help="Include user IDs.")
@click.option("--includewebloginenabled", is_flag=True, default=False, help="Include web login enabled status.")
@click.option("--includeimage", is_flag=True, default=False, help="Include user images.")
@click.option("--includeuseradminenabled", is_flag=True, default=False, help="Include user admin enabled status.")
@click.pass_context
def user_list(
    ctx, context_name, pattern, includeguests, includeid, includewebloginenabled, includeimage, includeuseradminenabled
):
    """List users in a context."""
    client = ctx.obj["ox_client"]

    try:
        result = client.users.list(
            context_name,
            pattern=pattern if pattern is not None else "*",
            include_guests=includeguests,
            include_id=includeid,
            include_weblogin_enabled=includewebloginenabled,
            include_image=includeimage,
            include_user_admin_enabled=includeuseradminenabled,
        )
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("create")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--given-name", required=True, help="Given (first) name.")
@click.option("--sur-name", required=True, help="Surname (last name).")
@click.option("--mail", required=True, help="Email address.")
@click.option("--password", default=None, help="Password (auto-generated if not provided).")
@click.option("--display-name", default=None, help="Display name.")
@click.option("--class-of-service", multiple=True, help="Class of service (can be specified multiple times).")
@click.option("--language", default=None, help="Language code.")
@click.option("--aliases", multiple=True, help="Email aliases (can be specified multiple times).")
@click.option("--timezone", default=None, help="Timezone.")
@click.option("--spam-level", type=click.Choice(["low", "medium", "high"]), default=None, help="Spam filter level.")
@click.option("--unified-quota", type=int, default=None, help="Unified quota in MB.")
@click.option("--mail-quota", type=int, default=None, help="Mail quota in MB.")
@click.option("--file-quota", type=int, default=None, help="File quota in MB.")
@click.option("--user-admin-enabled", is_flag=True, default=False, help="Enable user admin.")
@click.pass_context
def user_create(
    ctx,
    login,
    context_name,
    given_name,
    sur_name,
    mail,
    password,
    display_name,
    class_of_service,
    language,
    aliases,
    timezone,
    spam_level,
    unified_quota,
    mail_quota,
    file_quota,
    user_admin_enabled,
):
    """Create a new user."""
    client = ctx.obj["ox_client"]

    generated_password = False
    if password is None:
        password = _generate_password()
        generated_password = True

    kwargs = {
        "login": login,
        "context": context_name,
        "given_name": given_name,
        "sur_name": sur_name,
        "mail": mail,
        "password": password,
    }

    if display_name is not None:
        kwargs["display_name"] = display_name
    if class_of_service:
        kwargs["class_of_service"] = list(class_of_service)
    if language is not None:
        kwargs["language"] = language
    if aliases:
        kwargs["aliases"] = list(aliases)
    if timezone is not None:
        kwargs["timezone"] = timezone
    if spam_level is not None:
        kwargs["spam_level"] = spam_level
    if unified_quota is not None:
        kwargs["unified_quota"] = unified_quota
    if mail_quota is not None:
        kwargs["mail_quota"] = mail_quota
    if file_quota is not None:
        kwargs["file_quota"] = file_quota
    if user_admin_enabled:
        kwargs["user_admin_enabled"] = True

    try:
        result = client.users.create(**kwargs)
        _print_json(result)

        if generated_password:
            click.echo(f"\nGenerated password: {password}")

        click.echo(f"\n{MX_RECORDS}")
    except OXConflictError:
        click.echo("Error: User already exists.", err=True)
        raise SystemExit(1)
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("get")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--includeid", is_flag=True, default=False, help="Include user ID.")
@click.option("--includewebloginenabled", is_flag=True, default=False, help="Include web login enabled status.")
@click.option("--includeimage", is_flag=True, default=False, help="Include user image.")
@click.option("--includepermissions", is_flag=True, default=False, help="Include user permissions.")
@click.option("--includeuseradminenabled", is_flag=True, default=False, help="Include user admin enabled status.")
@click.pass_context
def user_get(
    ctx,
    login,
    context_name,
    includeid,
    includewebloginenabled,
    includeimage,
    includepermissions,
    includeuseradminenabled,
):
    """Get user details."""
    client = ctx.obj["ox_client"]

    try:
        result = client.users.get(
            login,
            context_name,
            include_id=includeid,
            include_weblogin_enabled=includewebloginenabled,
            include_image=includeimage,
            include_permissions=includepermissions,
            include_user_admin_enabled=includeuseradminenabled,
        )
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: User not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("update")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--given-name", default=None, help="Given (first) name.")
@click.option("--sur-name", default=None, help="Surname (last name).")
@click.option("--mail", default=None, help="Email address.")
@click.option("--password", default=None, help="Password.")
@click.option("--display-name", default=None, help="Display name.")
@click.option("--class-of-service", multiple=True, help="Class of service (can be specified multiple times).")
@click.option("--language", default=None, help="Language code.")
@click.option("--aliases", multiple=True, help="Email aliases (can be specified multiple times).")
@click.option("--timezone", default=None, help="Timezone.")
@click.option("--spam-level", type=click.Choice(["low", "medium", "high"]), default=None, help="Spam filter level.")
@click.option("--unified-quota", type=int, default=None, help="Unified quota in MB.")
@click.option("--mail-quota", type=int, default=None, help="Mail quota in MB.")
@click.option("--file-quota", type=int, default=None, help="File quota in MB.")
@click.option("--user-admin-enabled/--no-user-admin-enabled", default=None, help="Enable or disable user admin.")
@click.pass_context
def user_update(
    ctx,
    login,
    context_name,
    given_name,
    sur_name,
    mail,
    password,
    display_name,
    class_of_service,
    language,
    aliases,
    timezone,
    spam_level,
    unified_quota,
    mail_quota,
    file_quota,
    user_admin_enabled,
):
    """Update an existing user."""
    client = ctx.obj["ox_client"]

    fields = {}
    if given_name is not None:
        fields["given_name"] = given_name
    if sur_name is not None:
        fields["sur_name"] = sur_name
    if mail is not None:
        fields["mail"] = mail
    if password is not None:
        fields["password"] = password
    if display_name is not None:
        fields["display_name"] = display_name
    if class_of_service:
        fields["class_of_service"] = list(class_of_service)
    if language is not None:
        fields["language"] = language
    if aliases:
        fields["aliases"] = list(aliases)
    if timezone is not None:
        fields["timezone"] = timezone
    if spam_level is not None:
        fields["spam_level"] = spam_level
    if unified_quota is not None:
        fields["unified_quota"] = unified_quota
    if mail_quota is not None:
        fields["mail_quota"] = mail_quota
    if file_quota is not None:
        fields["file_quota"] = file_quota
    if user_admin_enabled is not None:
        fields["user_admin_enabled"] = user_admin_enabled

    if not fields:
        click.echo("No changes specified.")
        return

    try:
        result = client.users.update(login, context_name, **fields)
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: User not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("delete")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--reassignuser", default=None, help="Reassign data to this user login.")
@click.pass_context
def user_delete(ctx, login, context_name, reassignuser):
    """Delete a user."""
    client = ctx.obj["ox_client"]

    try:
        client.users.delete(login, context_name, reassign_user=reassignuser)
        click.echo(f"User '{login}' deleted successfully.")
    except OXNotFoundError:
        click.echo("Error: User not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("permission-get")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.pass_context
def user_permission_get(ctx, login, context_name):
    """Get user permissions."""
    client = ctx.obj["ox_client"]
    try:
        result = client.users.get_permissions(login, context_name)
        _print_json(result)
    except OXNotFoundError:
        click.echo("Error: User not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("permission-update")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.option("--send/--no-send", default=None, help="Allow sending mail.")
@click.option("--receive/--no-receive", default=None, help="Allow receiving mail.")
@click.option("--maillogin/--no-maillogin", default=None, help="Allow mail login.")
@click.option("--weblogin/--no-weblogin", default=None, help="Allow web login.")
@click.option("--editpassword/--no-editpassword", default=None, help="Allow editing password.")
@click.pass_context
def user_permission_update(ctx, login, context_name, send, receive, maillogin, weblogin, editpassword):
    """Update user permissions."""
    client = ctx.obj["ox_client"]

    try:
        client.users.update_permissions(
            login,
            context_name,
            send=send,
            receive=receive,
            maillogin=maillogin,
            weblogin=weblogin,
            edit_password=editpassword,
        )
        click.echo("Permissions updated successfully.")
    except OXNotFoundError:
        click.echo("Error: User not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("check-login")
@click.argument("login")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.pass_context
def user_check_login(ctx, login, context_name):
    """Check if a login name is available."""
    client = ctx.obj["ox_client"]
    try:
        exists = client.users.check_login(login, context_name)
        if exists:
            click.echo(f"Login '{login}' exists in context '{context_name}'.")
        else:
            click.echo(f"Login '{login}' does NOT exist in context '{context_name}'.")
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)


@user.command("amount")
@click.option("--context", "context_name", required=True, help="Context name or ID.")
@click.pass_context
def user_amount(ctx, context_name):
    """Get the number of users in a context."""
    client = ctx.obj["ox_client"]
    try:
        result = client.users.count(context_name)
        click.echo(f"Number of users in context '{context_name}': {result}")
    except OXNotFoundError:
        click.echo("Error: Context not found.", err=True)
        raise SystemExit(1)
    except OXCloudError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1)
