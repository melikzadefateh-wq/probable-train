import discord
from discord.ext import commands
import os
import asyncio
from config import TOKEN

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")

    async def load_cogs():
        for filename in os.listdir("./cogs"):
                if filename.endswith(".py"):
                            await bot.load_extension(f"cogs.{filename[:-3]}")

                            async def main():
                                async with bot:
                                        await load_cogs()
        await bot.start(TOKEN)

def main():
    raise NotImplementedError
                            
asyncio.run(main())