import discord

PINK = 0xFF4D8D

def marriage_embed(author, partner):
    embed = discord.Embed(
        title="💍 Новая семья",
        description=f"❤️ {author.mention} и {partner.mention} теперь супруги!",
        color=PINK
    )

    embed.set_footer(text="Bleeding Edge")
    return embed