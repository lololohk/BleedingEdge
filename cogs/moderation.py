@app_commands.command(
    name="kick",
    description="Выгнать участника"
)
@app_commands.default_permissions(kick_members=True)
async def kick(
    self,
    interaction: discord.Interaction,
    member: discord.Member,
    reason: str = "Не указана"
):
    if member == interaction.user:
        await interaction.response.send_message(
            embed=error("Нельзя выгнать самого себя."),
            ephemeral=True
        )
        return

    if member == interaction.guild.owner:
        await interaction.response.send_message(
            embed=error("Нельзя выгнать владельца сервера."),
            ephemeral=True
        )
        return

    if member.top_role >= interaction.guild.me.top_role:
        await interaction.response.send_message(
            embed=error("Роль этого участника выше или равна роли бота."),
            ephemeral=True
        )
        return

    try:
        await member.kick(reason=reason)

        await interaction.response.send_message(
            embed=success(f"✅ {member.mention} был выгнан.\nПричина: {reason}")
        )

    except discord.Forbidden:
        await interaction.response.send_message(
            embed=error("У меня нет прав, чтобы выгнать этого участника."),
            ephemeral=True
        )

    except Exception as e:
        await interaction.response.send_message(
            embed=error(f"Произошла ошибка:\n```{e}```"),
            ephemeral=True
        )