import discord

from database.database import cursor, db


class AdminLoveModal(discord.ui.Modal, title="❤️ Изменить любовь"):

    user_id = discord.ui.TextInput(
        label="ID пользователя",
        placeholder="Введите Discord ID...",
        required=True
    )

    amount = discord.ui.TextInput(
        label="Количество любви",
        placeholder="Например: 500 или -250",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        try:
            user_id = int(self.user_id.value)
            amount = int(self.amount.value)
        except ValueError:
            await interaction.response.send_message(
                "❌ Введите корректные числа.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT love FROM marriages WHERE user_id = ?",
            (user_id,)
        )

        row = cursor.fetchone()

        if row is None:
            await interaction.response.send_message(
                "❌ Пользователь не состоит в браке.",
                ephemeral=True
            )
            return

        new_love = row[0] + amount

        if new_love < 0:
            new_love = 0

        cursor.execute(
            "UPDATE marriages SET love = ? WHERE user_id = ?",
            (new_love, user_id)
        )

        cursor.execute(
            "UPDATE marriages SET love = ? WHERE user_id = (SELECT partner_id FROM marriages WHERE user_id = ?)",
            (new_love, user_id)
        )

        db.commit()

        embed = discord.Embed(
            title="❤️ Любовь изменена",
            color=discord.Color.green()
        )

        embed.add_field(
            name="Пользователь",
            value=f"`{user_id}`",
            inline=True
        )

        embed.add_field(
            name="Новое значение",
            value=f"❤️ {new_love}",
            inline=True
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )