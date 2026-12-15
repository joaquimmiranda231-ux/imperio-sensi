
import discord
from discord import app_commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    await tree.sync()
    print(f"👑 IMPÉRIO SENSI online: {client.user}")

@tree.command(name="ajuda", description="Veja os comandos do bot")
async def ajuda(interaction: discord.Interaction):
    await interaction.response.send_message(
        "👑 **IMPÉRIO SENSI | SLVA**\n\n"
        "🎯 `/sensi` - Sugestão de sensibilidade\n"
        "🎮 `/hud` - Sugestão de HUD\n"
        "📱 `/dpi` - Orientação de DPI"
    )

@tree.command(name="sensi", description="Gere uma sugestão de sensibilidade")
@app_commands.describe(
    celular="Modelo do seu celular",
    estilo="Seu estilo de jogo"
)
@app_commands.choices(estilo=[
    app_commands.Choice(name="Puxar capa", value="capa"),
    app_commands.Choice(name="Precisão", value="precisao"),
    app_commands.Choice(name="Equilibrado", value="equilibrado")
])
async def sensi(
    interaction: discord.Interaction,
    celular: str,
    estilo: app_commands.Choice[str]
):
    presets = {
        "capa": [190, 185, 180, 175, 165, 150],
        "precisao": [175, 170, 165, 160, 150, 140],
        "equilibrado": [185, 180, 175, 170, 160, 145]
    }

    g, r, x2, x4, awm, olho = presets[estilo.value]

    await interaction.response.send_message(
        f"👑 **IMPÉRIO SENSI | SLVA**\n\n"
        f"📱 Celular: {celular}\n"
        f"🎮 Estilo: {estilo.name}\n\n"
        f"🔴 Geral: {g}\n"
        f"🔴 Red Dot: {r}\n"
        f"🔴 Mira 2x: {x2}\n"
        f"🔴 Mira 4x: {x4}\n"
        f"🔴 AWM: {awm}\n"
        f"🔴 Olhadinha: {olho}\n\n"
        "⚠️ Sugestão inicial. Ajuste conforme sua jogabilidade."
    )

@tree.command(name="dpi", description="Veja uma orientação de DPI")
@app_commands.describe(dpi_atual="Sua DPI atual")
async def dpi(interaction: discord.Interaction, dpi_atual: int):
    await interaction.response.send_message(
        f"📱 DPI informada: {dpi_atual}\n"
        "👑 IMPÉRIO SENSI | SLVA\n"
        "Faça alterações gradualmente e teste no treinamento."
    )

@tree.command(name="hud", description="Receba uma sugestão de HUD")
async def hud(interaction: discord.Interaction):
    await interaction.response.send_message(
        "👑 **IMPÉRIO SENSI | HUD**\n\n"
        "Escolha um HUD confortável para sua tela.\n"
        "Você pode começar com 3 ou 4 dedos e ajustar "
        "a posição dos botões conforme sua preferência."
    )

if not TOKEN:
    raise RuntimeError("Configure o segredo DISCORD_TOKEN.")

client.run(TOKEN)
