import click
from flask.cli import with_appcontext
from src.database import create_user, update_user, delete_user

@click.group()
def user():
    """User management commands."""
    pass

@user.command('create')
@click.argument('username')
@click.argument('password')
@click.argument('email')
@click.argument('full_name')
@click.argument('role')
@with_appcontext
def create_user_command(username, password, email, full_name, role):
    """Create a new user."""
    try:
        create_user(username, password, email, full_name, role)
        click.echo(f'User "{username}" created successfully.')
    except ValueError as e:
        click.echo(e)

@user.command('update')
@click.argument('username')
@click.option('--password')
@click.option('--email')
@click.option('--full_name')
@click.option('--role')
@with_appcontext
def update_user_command(username, password, email, full_name, role):
    """Update an existing user."""
    update_user(username, password, email, full_name, role)
    click.echo(f'User "{username}" updated successfully.')

@user.command('delete')
@click.argument('username')
@with_appcontext
def delete_user_command(username):
    """Delete a user."""
    delete_user(username)
    click.echo(f'User "{username}" deleted successfully.')

def register_commands(app):
    app.cli.add_command(user)
