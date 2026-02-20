import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

GENERAL_CHANNEL_NAME = "general"  # Change this if your channel has a different name

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name=GENERAL_CHANNEL_NAME)
    if channel:
        await channel.send(f"Welcome {member.mention}!")

bot.run("YOUR_BOT_TOKEN")  # Replace with your actual bot token
