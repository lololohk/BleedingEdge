import random
import discord
from discord.ext import commands
from discord import app_commands

from database.database import cursor, db


class Romance(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="kiss",
        description="Поцеловать своего супруга"
    )
    async def kiss(self, interaction: discord.Interaction):

        cursor.execute(
            "SELECT partner_id, love FROM marriages WHERE user_id=?",
            (interaction.user.id,)
        )

        data = cursor.fetchone()

        if not data:
            await interaction.response.send_message(
                "💔 Сначала нужно вступить в брак.",
                ephemeral=True
            )
            return

        partner_id, love = data

        partner = interaction.guild.get_member(partner_id)

        plus = random.randint(3, 8)
        love += plus

        cursor.execute(
            "UPDATE marriages SET love=? WHERE user_id=?",
            (love, interaction.user.id)
        )

        cursor.execute(
            "UPDATE marriages SET love=? WHERE user_id=?",
            (love, partner_id)
        )

        db.commit()

        embed = discord.Embed(
            title="💋 Поцелуй",
            description=(
                f"{interaction.user.mention} нежно поцеловал(а) "
                f"{partner.mention} ❤️"
            ),
            color=0xFF4D8D
        )

        embed.add_field(
            name="💕 Любовь",
            value=f"+{plus}\nТеперь: **{love} ❤️**",
            inline=False
        )

        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(
        Romance(bot),
        guild=discord.Object(id=1522624081143402647)
    )