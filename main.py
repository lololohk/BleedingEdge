import os
import asyncio

import discord
from discord.ext import commands

import database.database
from config import TOKEN

GUILD_ID = 1522624081143402647

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)


async def load_extensions():
    for filename in os.listdir("cogs"):
        if filename.endswith(".py") and filename != "__init__.py":
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"✅ Загружен: {filename}")
            except Exception as e:
                print(f"❌ Ошибка в {filename}: {e}")


@bot.event
async def on_ready():
    print("=" * 40)
    print(f"🤖 Бот запущен как {bot.user}")
    print("=" * 40)

    try:
        synced = await bot.tree.sync(guild=discord.Object(id=GUILD_ID))
        print(f"✅ Синхронизировано {len(synced)} slash-команд")
    except Exception as e:
        print(f"❌ Ошибка синхронизации: {e}")


@bot.tree.error
async def on_app_command_error(interaction: discord.Interaction, error):
    import traceback

    print("\n========== ОШИБКА SLASH-КОМАНДЫ ==========")
    traceback.print_exception(type(error), error, error.__traceback__)
    print("==========================================\n")

    if not interaction.response.is_done():
        await interaction.response.send_message(
            "❌ Произошла ошибка при выполнении команды.",
            ephemeral=True
        )


async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())