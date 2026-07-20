import discord
from discord.ext import commands
from discord import app_commands

from database.database import cursor
from views.adopt_view import AdoptView


class Children(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="adopt",
        description="Предложить пользователю стать ребёнком"
    )
    async def adopt(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):
        # Нельзя усыновить самого себя
        if member.id == interaction.user.id:
            await interaction.response.send_message(
                "❌ Нельзя усыновить самого себя.",
                ephemeral=True
            )
            return

        # Проверяем брак
        cursor.execute(
            "SELECT partner_id FROM marriages WHERE user_id=?",
            (interaction.user.id,)
        )

        marriage = cursor.fetchone()

        if marriage is None:
            await interaction.response.send_message(
                "❌ Сначала вступите в брак.",
                ephemeral=True
            )
            return

        partner_id = marriage[0]

        # Нельзя усыновить супруга
        if member.id == partner_id:
            await interaction.response.send_message(
                "❌ Нельзя усыновить своего супруга.",
                ephemeral=True
            )
            return

        # Проверяем, не является ли пользователь уже ребёнком
        cursor.execute(
            "SELECT child_id FROM children WHERE child_id=?",
            (member.id,)
        )

        if cursor.fetchone():
            await interaction.response.send_message(
                "❌ Этот пользователь уже состоит в семье.",
                ephemeral=True
            )
            return

        partner = interaction.guild.get_member(partner_id)

        if partner is None:
            await interaction.response.send_message(
                "❌ Ваш супруг не найден на сервере.",
                ephemeral=True
            )
            return

        embed = discord.Embed(
            title="👶 Предложение стать ребёнком",
            description=(
                f"{interaction.user.mention} ❤️ {partner.mention}\n\n"
                f"хотят принять {member.mention} в свою семью.\n\n"
                "Нажми кнопку ниже, чтобы принять или отказаться."
            ),
            color=discord.Color.green()
        )

        await interaction.response.send_message(
            embed=embed,
            view=AdoptView(
                interaction.user,
                partner,
                member
            )
        )

    @app_commands.command(
        name="children",
        description="Показать детей вашей семьи"
    )
    async def children(
        self,
        interaction: discord.Interaction
    ):
        cursor.execute(
            """
            SELECT child_id
            FROM children
            WHERE parent1_id=? OR parent2_id=?
            """,
            (interaction.user.id, interaction.user.id)
        )

        children = cursor.fetchall()

        embed = discord.Embed(
            title="👶 Дети семьи",
            color=discord.Color.blurple()
        )

        if not children:
            embed.description = "У вас пока нет детей."
        else:
            text = ""

            for child in children:
                member = interaction.guild.get_member(child[0])

                if member:
                    text += f"• {member.mention}\n"
                else:
                    text += f"• Пользователь ({child[0]})\n"

            embed.description = text

        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="parents",
        description="Показать своих родителей"
    )
    async def parents(
        self,
        interaction: discord.Interaction
    ):
        cursor.execute(
            """
            SELECT parent1_id, parent2_id
            FROM children
            WHERE child_id=?
            """,
            (interaction.user.id,)
        )

        family = cursor.fetchone()

        if family is None:
            await interaction.response.send_message(
                "❌ У вас нет родителей в системе.",
                ephemeral=True
            )
            return

        parent1 = interaction.guild.get_member(family[0])
        parent2 = interaction.guild.get_member(family[1])

        embed = discord.Embed(
            title="👨‍👩‍👧 Ваши родители",
            color=discord.Color.gold()
        )

        embed.add_field(
            name="👨 Родитель 1",
            value=parent1.mention if parent1 else f"`{family[0]}`",
            inline=False
        )

        embed.add_field(
            name="👩 Родитель 2",
            value=parent2.mention if parent2 else f"`{family[1]}`",
            inline=False
        )

        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(
        Children(bot),
        guild=discord.Object(id=1522624081143402647)
    )