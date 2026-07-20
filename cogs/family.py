import discord
from discord.ext import commands
from discord import app_commands
from datetime import datetime

from database.database import cursor, db


class Family(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="family",
        description="Посмотреть свою семью"
    )
    async def family(self, interaction: discord.Interaction):

        cursor.execute(
            "SELECT partner_id, married_at, love FROM marriages WHERE user_id=?",
            (interaction.user.id,)
        )

        marriage = cursor.fetchone()

        if marriage is None:
            await interaction.response.send_message(
                "💔 Вы не состоите в браке.",
                ephemeral=True
            )
            return

        partner_id, married_at, love = marriage

        partner = interaction.guild.get_member(partner_id)

        # Получаем детей
        cursor.execute(
            """
            SELECT child_id
            FROM children
            WHERE parent1_id=? OR parent2_id=?
            """,
            (interaction.user.id, interaction.user.id)
        )

        children = cursor.fetchall()

        if children:
            children_text = ""

            for child in children:
                member = interaction.guild.get_member(child[0])

                if member:
                    children_text += f"👶 {member.mention}\n"
                else:
                    children_text += f"👶 <@{child[0]}>\n"
        else:
            children_text = "Нет детей."

        date = datetime.strptime(married_at, "%d.%m.%Y %H:%M")
        days = (datetime.now() - date).days

        embed = discord.Embed(
            title="💍 Семья",
            color=0xFF4D8D
        )

        embed.add_field(
            name="❤️ Супруг(а)",
            value=partner.mention if partner else f"<@{partner_id}>",
            inline=False
        )

        embed.add_field(
            name="👶 Дети",
            value=children_text,
            inline=False
        )

        embed.add_field(
            name="📅 Дата свадьбы",
            value=married_at,
            inline=True
        )

        embed.add_field(
            name="⏳ Вместе",
            value=f"{days} дней",
            inline=True
        )

        embed.add_field(
            name="💕 Любовь",
            value=f"{love} ❤️",
            inline=True
        )

        embed.set_thumbnail(url=interaction.user.display_avatar.url)
        embed.set_footer(text="Bleeding Edge • Family System")

        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="divorce",
        description="Развестись с супругом"
    )
    async def divorce(self, interaction: discord.Interaction):

        cursor.execute(
            "SELECT partner_id FROM marriages WHERE user_id=?",
            (interaction.user.id,)
        )

        marriage = cursor.fetchone()

        if marriage is None:
            await interaction.response.send_message(
                "💔 Вы не состоите в браке.",
                ephemeral=True
            )
            return

        partner_id = marriage[0]

        # Удаляем записи о браке
        cursor.execute(
            "DELETE FROM marriages WHERE user_id=?",
            (interaction.user.id,)
        )

        cursor.execute(
            "DELETE FROM marriages WHERE user_id=?",
            (partner_id,)
        )

        # Удаляем детей семьи
        cursor.execute(
            """
            DELETE FROM children
            WHERE (parent1_id=? AND parent2_id=?)
               OR (parent1_id=? AND parent2_id=?)
            """,
            (
                interaction.user.id,
                partner_id,
                partner_id,
                interaction.user.id
            )
        )

        db.commit()

        partner = interaction.guild.get_member(partner_id)

        embed = discord.Embed(
            title="💔 Развод",
            description=(
                f"{interaction.user.mention} развёлся с "
                f"{partner.mention if partner else f'<@{partner_id}>'}."
            ),
            color=discord.Color.red()
        )

        embed.add_field(
            name="👶 Дети",
            value="Все дети были удалены из семейной системы.",
            inline=False
        )

        embed.set_footer(text="Bleeding Edge • Family System")

        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(
        Family(bot),
        guild=discord.Object(id=1522624081143402647)
    )