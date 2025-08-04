import discord
from discord import app_commands
from discord.ext import commands
import os  # <- dodane, by móc czytać zmienne środowiskowe

GUILD_ID = 1350226076823195769
YOUR_USER_ID = 814104433835245578  # ← 🛑 Wstaw tutaj swoje ID użytkownika Discord

intents = discord.Intents.default()
client = commands.Bot(command_prefix="!", intents=intents)
tree = client.tree

@tree.command(name="setup", description="Tworzy wpis według szablonu", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(
    walor="Wpisz nazwę waloru (np. BTC/USDT)",
    giełda="Wybierz giełdę",
    handel="Rodzaj handlu",
    interwał="Wybierz interwał",
    cena_wejscia="Wpisz cenę wejścia",
    sl="Wpisz stop loss (SL)",
    link="Wklej link (np. screen z TradingView)",
    opis="Dodaj krótki opis lub komentarz"
)
@app_commands.choices(
    giełda=[
        app_commands.Choice(name="Binance", value="Binance"),
        app_commands.Choice(name="KuCoin", value="KuCoin"),
        app_commands.Choice(name="Mexc", value="Mexc")
    ],
    handel=[
        app_commands.Choice(name="SPOT", value="SPOT"),
        app_commands.Choice(name="Futures", value="Futures"),
        app_commands.Choice(name="SPOT long term", value="SPOT long term")
    ],
    interwał=[
        app_commands.Choice(name="1D-1W", value="1D-1W"),
        app_commands.Choice(name="4H-2H", value="4H-2H"),
        app_commands.Choice(name="1H-m15", value="1H-m15")
    ]
)
async def setup(
    interaction: discord.Interaction,
    walor: str,
    giełda: app_commands.Choice[str],
    handel: app_commands.Choice[str],
    interwał: app_commands.Choice[str],
    cena_wejscia: str,
    sl: str,
    link: str,
    opis: str = ""
):
    # 🔐 Ograniczenie do jednego użytkownika
    if interaction.user.id != YOUR_USER_ID:
        await interaction.response.send_message("❌ Nie masz uprawnień do użycia tej komendy.", ephemeral=True)
        return

    embed = discord.Embed(title="📝 Podsumowanie wpisu", color=discord.Color.greyple())
    embed.add_field(name="Walor", value=walor, inline=True)
    embed.add_field(name="Giełda", value=giełda.name, inline=True)
    embed.add_field(name="Handel", value=handel.name, inline=True)
    embed.add_field(name="Interwał", value=interwał.name, inline=True)
    embed.add_field(name="Cena wejścia", value=cena_wejscia, inline=True)
    embed.add_field(name="SL", value=sl, inline=True)
    embed.add_field(name="Link", value=link, inline=False)
    if opis:
        embed.add_field(name="Opis", value=opis, inline=False)

    await interaction.response.send_message(f"Link: {link}")  # Osobna wiadomość z linkiem
    await interaction.followup.send(embed=embed)              # Embed z resztą

@client.event
async def on_ready():
    print(f"✅ Zalogowano jako {client.user}")
    try:
        synced = await tree.sync(guild=discord.Object(id=GUILD_ID))
        print(f"🔄 Zsynchronizowano {len(synced)} komend.")
    except Exception as e:
        print(f"❌ Błąd synchronizacji: {e}")

# uruchamiamy bota, token pobierany ze zmiennej środowiskowej
client.run(os.getenv("DISCORD_TOKEN"))
