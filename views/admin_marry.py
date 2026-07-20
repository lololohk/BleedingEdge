import discord
from datetime import datetime

from database.database import cursor, db
from config import START_LOVE


class AdminMarryModal(discord.ui.Modal, title="💍 Поженить пользователей"):

    user1 = discord.ui.TextInput(
        label="ID первого пользователя",
        placeholder="Введите Discord ID",
        required=True
    )

    user2 = discord.ui.TextInput(
        label="ID второго пользователя",
        placeholder="Введите Discord ID",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        try:
            user1 = int(self.user1.value)
            user2 = int(self.user2.value)
        except ValueError:
            await interaction.response.send_message(
                "❌ ID должны быть числами.",
                ephemeral=True
            )
            return

        if user1 == user2:
            await interaction.response.send_message(
                "❌ Нельзя поженить пользователя самого на себе.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT 1 FROM marriages WHERE user_id = ?",
            (user1,)
        )

        if cursor.fetchone():
            await interaction.response.send_message(
                "❌ Первый пользователь уже состоит в браке.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT 1 FROM marriages WHERE user_id = ?",
            (user2,)
        )

        if cursor.fetchone():
            await interaction.response.send_message(
                "❌ Второй пользователь уже состоит в браке.",
                ephemeral=True
            )
            return

        # Такой же формат даты, как использует /family
        married_at = datetime.now().strftime("%d.%m.%Y %H:%M")

        cursor.execute(
            """
            INSERT INTO marriages
            (guild_id, user_id, partner_id, married_at, love)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                interaction.guild.id,
                user1,
                user2,
                married_at,
                START_LOVE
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
                user2,
                user1,
                married_at,
                START_LOVE
            )
        )

        db.commit()

        member1 = interaction.guild.get_member(user1)
        member2 = interaction.guild.get_member(user2)

        embed = discord.Embed(
            title="💍 Администратор зарегистрировал брак",
            color=discord.Color.green()
        )

        embed.add_field(
            name="👤 Первый супруг",
            value=member1.mention if member1 else f"<@{user1}>",
            inline=False
        )

        embed.add_field(
            name="👤 Второй супруг",
            value=member2.mention if member2 else f"<@{user2}>",
            inline=False
        )

        embed.add_field(
            name="📅 Дата",
            value=married_at,
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )