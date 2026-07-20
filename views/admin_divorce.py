import discord

from database.database import cursor, db


class AdminDivorceModal(discord.ui.Modal, title="💍 Развести пользователя"):

    user_id = discord.ui.TextInput(
        label="ID пользователя",
        placeholder="Введите Discord ID...",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        try:
            user_id = int(self.user_id.value)
        except ValueError:
            await interaction.response.send_message(
                "❌ ID должен быть числом.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT partner_id FROM marriages WHERE user_id = ?",
            (user_id,)
        )

        row = cursor.fetchone()

        if row is None:
            await interaction.response.send_message(
                "❌ Пользователь не состоит в браке.",
                ephemeral=True
            )
            return

        partner_id = row[0]

        cursor.execute(
            "DELETE FROM marriages WHERE user_id = ?",
            (user_id,)
        )

        cursor.execute(
            "DELETE FROM marriages WHERE user_id = ?",
            (partner_id,)
        )

        db.commit()

        embed = discord.Embed(
            title="💍 Брак удалён",
            description=(
                f"Пользователь `{user_id}` успешно разведён.\n"
                f"Партнёр: `{partner_id}`"
            ),
            color=discord.Color.green()
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )