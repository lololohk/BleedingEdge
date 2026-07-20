import discord

from database.database import cursor, db


class AdminChildrenModal(discord.ui.Modal, title="👶 Удалить ребёнка"):

    child_id = discord.ui.TextInput(
        label="ID ребёнка",
        placeholder="Введите Discord ID ребёнка...",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        try:
            child_id = int(self.child_id.value)
        except ValueError:
            await interaction.response.send_message(
                "❌ ID должен быть числом.",
                ephemeral=True
            )
            return

        cursor.execute(
            "SELECT * FROM children WHERE child_id = ?",
            (child_id,)
        )

        if cursor.fetchone() is None:
            await interaction.response.send_message(
                "❌ Такой ребёнок не найден.",
                ephemeral=True
            )
            return

        cursor.execute(
            "DELETE FROM children WHERE child_id = ?",
            (child_id,)
        )

        db.commit()

        embed = discord.Embed(
            title="👶 Ребёнок удалён",
            description=f"Ребёнок `{child_id}` успешно удалён из базы.",
            color=discord.Color.green()
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )