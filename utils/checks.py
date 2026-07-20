from discord import app_commands


def moderator():
    return app_commands.checks.has_permissions(
        moderate_members=True
    )


def administrator():
    return app_commands.checks.has_permissions(
        administrator=True
    )