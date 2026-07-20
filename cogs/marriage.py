import discord
from discord.ext import commands
from discord import app_commands

from views.marriage_view import MarriageView


class Marriage(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="marry",
        description="Сделать предложение"
    )
    async def marry(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        if member == interaction.user:
            await interaction.response.send_message(
                "❌ Нельзя жениться на самом себе.",
                ephemeral=True
            )
            return

        embed = discord.Embed(
            title="💍 Предложение руки и сердца",
            description=(
                f"{interaction.user.mention} хочет вступить в брак с "
                f"{member.mention}\n\n"
                f"❤️ {member.mention}, ты согласен(на)?"
            ),
            color=0xFF4D8D
        )

        await interaction.response.send_message(
            embed=embed,
            view=MarriageView(interaction.user, member)
        )


async def setup(bot):
    await bot.add_cog(
        Marriage(bot),
        guild=discord.Object(id=1522624081143402647)
    )