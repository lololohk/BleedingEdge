import discord

from config import ADMIN_PASSWORD
from views.admin_panel import AdminPanelView


class AdminModal(discord.ui.Modal, title="🔐 Админ-панель"):

    password = discord.ui.TextInput(
        label="Пароль",
        placeholder="Введите пароль...",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        try:
            print("ADMIN PASSWORD:", ADMIN_PASSWORD)
            print("USER PASSWORD:", self.password.value)

            if str(self.password.value) != str(ADMIN_PASSWORD):
                await interaction.response.send_message(
                    "❌ Неверный пароль.",
                    ephemeral=True
                )
                return

            embed = discord.Embed(
                title="🛠 Админ-панель",
                description="Добро пожаловать!",
                color=discord.Color.green()
            )

            await interaction.response.send_message(
                embed=embed,
                view=AdminPanelView(),
                ephemeral=True
            )

        except Exception as e:
            print(e)
            await interaction.response.send_message(
                f"Ошибка:\n```{e}```",
                ephemeral=True
            )