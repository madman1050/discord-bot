import os
import discord
from discord.ext import commands

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"ربات آنلاین شد: {bot.user}")

@bot.command()
async def signal(ctx):
    await ctx.send("سیگنال تست: ربات با موفقیت فعال است!")

bot.run(TOKEN)
