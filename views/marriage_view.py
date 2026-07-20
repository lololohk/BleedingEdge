import discord
from datetime import datetime

from database.database import cursor, db


class MarriageView(discord.ui.View):
    def __init__(self, author: discord.Member, partner: discord.Member):
        super().__init__(timeout=60)

        self.author = author
        self.partner = partner

    @discord.ui.button(
        label="❤️ Принять",
        style=discord.ButtonStyle.green
    )
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.id != self.partner.id:
            await interaction.response.send_message(
                "❌ Только пользователь, которому сделали предложение, может ответить.",
                ephemeral=True
            )
            return

        # Проверяем, не состоят ли уже в браке
        cursor.execute(
            "SELECT user_id FROM marriages WHERE user_id=? OR user_id=?",
            (self.author.id, self.partner.id)
        )

        if cursor.fetchone():
            await interaction.response.send_message(
                "❌ Один из пользователей уже состоит в браке.",
                ephemeral=True
            )
            return

        date = datetime.now().strftime("%d.%m.%Y %H:%M")

        cursor.execute(
            """
            INSERT INTO marriages
            (guild_id, user_id, partner_id, married_at, love)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                interaction.guild.id,
                self.author.id,
                self.partner.id,
                date,
                0
            )
        )

        cursor.execute(
            """
            INSERT INTO marriages
            (guild_id, user_id, partner_id, married_at, love)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                interaction.guild.id,
                self.partner.id,
                self.author.id,
                date,
                0
            )
        )

        db.commit()

        embed = discord.Embed(
            title="💍 Новая семья",
            description=(
                f"❤️ {self.author.mention} и {self.partner.mention}\n\n"
                f"Теперь вы официально супруги!\n\n"
                f"📅 Дата свадьбы: **{date}**"
            ),
            color=0xFF4D8D
        )

        embed.set_thumbnail(url=self.author.display_avatar.url)

        self.disable_all_items()

        await interaction.response.edit_message(
            embed=embed,
            view=self
        )

    @discord.ui.button(
        label="💔 Отказать",
        style=discord.ButtonStyle.red
    )
    async def decline(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.id != self.partner.id:
            await interaction.response.send_message(
                "❌ Только пользователь, которому сделали предложение, может ответить.",
                ephemeral=True
            )
            return

        embed = discord.Embed(
            title="💔 Предложение отклонено",
            description=f"{self.partner.mention} отказал(а) {self.author.mention}.",
            color=discord.Color.red()
        )

        self.disable_all_items()

        await interaction.response.edit_message(
            embed=embed,
            view=self
        )

    async def on_timeout(self):
        self.disable_all_items()