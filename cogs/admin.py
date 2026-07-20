import discord
from discord.ext import commands
from discord import app_commands

from config import OWNER_IDS
from views.admin_modal import AdminModal


class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="admin",
        description="Открыть админ-панель Bleeding Edge"
    )
    async def admin(self, interaction: discord.Interaction):

        # Проверяем владельца
        if interaction.user.id not in OWNER_IDS:
            await interaction.response.send_message(
                "⛔ У вас нет доступа к этой панели.",
                ephemeral=True
            )
            return

        # Открываем окно ввода пароля
        await interaction.response.send_modal(AdminModal())


async def setup(bot):
    await bot.add_cog(
        Admin(bot),
        guild=discord.Object(id=1522624081143402647)
    )