import discord

from config import OWNER_IDS

from views.admin_marry import AdminMarryModal
from views.admin_divorce import AdminDivorceModal
from views.admin_love import AdminLoveModal
from views.admin_children import AdminChildrenModal


class AdminPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=300)

    async def interaction_check(self, interaction: discord.Interaction):
        if interaction.user.id not in OWNER_IDS:
            await interaction.response.send_message(
                "❌ У вас нет доступа к панели.",
                ephemeral=True
            )
            return False
        return True

    # ---------- Первая строка ----------

    @discord.ui.button(
        label="💒 Поженить",
        style=discord.ButtonStyle.success,
        row=0
    )
    async def marry_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_modal(AdminMarryModal())

    @discord.ui.button(
        label="💍 Развести",
        style=discord.ButtonStyle.danger,
        row=0
    )
    async def divorce_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_modal(AdminDivorceModal())

    @discord.ui.button(
        label="❤️ Любовь",
        style=discord.ButtonStyle.success,
        row=0
    )
    async def love_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_modal(AdminLoveModal())

    # ---------- Вторая строка ----------

    @discord.ui.button(
        label="👶 Дети",
        style=discord.ButtonStyle.primary,
        row=1
    )
    async def children_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_modal(AdminChildrenModal())

    @discord.ui.button(
        label="👤 Семья",
        style=discord.ButtonStyle.secondary,
        row=1
    )
    async def family_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            "🚧 Модуль информации о семье пока не подключён.",
            ephemeral=True
        )

    @discord.ui.button(
        label="📊 Статистика",
        style=discord.ButtonStyle.secondary,
        row=1
    )
    async def stats_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            "🚧 Статистика пока не реализована.",
            ephemeral=True
        )

    # ---------- Третья строка ----------

    @discord.ui.button(
        label="🔄 Reload",
        style=discord.ButtonStyle.secondary,
        row=2
    )
    async def reload_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            "🚧 Reload пока не реализован.",
            ephemeral=True
        )

    @discord.ui.button(
        label="❌ Закрыть",
        style=discord.ButtonStyle.danger,
        row=2
    )
    async def close_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        for item in self.children:
            item.disabled = True

        await interaction.response.edit_message(view=self)