import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TOKEN")
REPORT_CHANNEL_ID = int(os.getenv("REPORT_CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
bot.REPORT_CHANNEL_ID = REPORT_CHANNEL_ID

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    await bot.load_extension("cogs.report")
    await bot.load_extension("cogs.actions")
    await bot.load_extension("cogs.history")

@bot.event
async def on_command_error(ctx, error):
    await ctx.send(f"⚠️ Error: {error}")

bot.run(TOKEN)
