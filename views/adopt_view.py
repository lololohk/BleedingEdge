import discord
from datetime import datetime

from database.database import cursor, db


class AdoptView(discord.ui.View):
    def __init__(
        self,
        parent1: discord.Member,
        parent2: discord.Member,
        child: discord.Member
    ):
        super().__init__(timeout=60)

        self.parent1 = parent1
        self.parent2 = parent2
        self.child = child

    @discord.ui.button(
        label="👶 Стать ребёнком",
        style=discord.ButtonStyle.green
    )
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.id != self.child.id:
            await interaction.response.send_message(
                "❌ Ответить может только тот, кому отправлено предложение.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT child_id FROM children WHERE child_id=?",
            (self.child.id,)
        )

        if cursor.fetchone():
            await interaction.response.send_message(
                "❌ Ты уже состоишь в семье.",
                ephemeral=True
            )
            return

        cursor.execute(
            """
            INSERT INTO children
            (child_id, parent1_id, parent2_id, adopted_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                self.child.id,
                self.parent1.id,
                self.parent2.id,
                datetime.now().strftime("%d.%m.%Y %H:%M")
            )
        )

        db.commit()

        for item in self.children:
            item.disabled = True

        embed = discord.Embed(
            title="👨‍👩‍👧 Новая семья",
            description=(
                f"🎉 {self.child.mention} теперь ребёнок\n"
                f"{self.parent1.mention} ❤️ {self.parent2.mention}"
            ),
            color=0x6DD66D
        )

        await interaction.response.edit_message(
            embed=embed,
            view=self
        )

    @discord.ui.button(
        label="❌ Отказаться",
        style=discord.ButtonStyle.red
    )
    async def decline(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.id != self.child.id:
            await interaction.response.send_message(
                "❌ Ответить может только тот, кому отправлено предложение.",
                ephemeral=True
            )
            return

        for item in self.children:
            item.disabled = True

        embed = discord.Embed(
            title="💔 Предложение отклонено",
            description=f"{self.child.mention} отказался стать ребёнком семьи.",
            color=discord.Color.red()
        )

        await interaction.response.edit_message(
            embed=embed,
            view=self
        )