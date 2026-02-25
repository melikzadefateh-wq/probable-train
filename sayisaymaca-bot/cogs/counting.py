import discord
from discord.ext import commands
import json
import random
import os

DATA_FILE = "data/counting.json"

def load_data():
    if not os.path.exists(DATA_FILE):
            return {
                        "current_number": 0,
                                    "last_user": None,
                                                "boom_numbers": [],
                                                            "block_start": 1,
                                                                        "block_end": 30
                                                                                }
                                                                                    with open(DATA_FILE, "r") as f:
                                                                                            return json.load(f)

                                                                                            def save_data(data):
                                                                                                with open(DATA_FILE, "w") as f:
                                                                                                        json.dump(data, f, indent=4)

                                                                                                        def generate_booms(start, end):
                                                                                                            return random.sample(range(start, end + 1), 2)

                                                                                                            class Counting(commands.Cog):
                                                                                                                def __init__(self, bot):
                                                                                                                        self.bot = bot

                                                                                                                            @commands.Cog.listener()
                                                                                                                                async def on_message(self, message):
                                                                                                                                        if message.author.bot:
                                                                                                                                                    return

                                                                                                                                                            if not message.content.isdigit():
                                                                                                                                                                        return

                                                                                                                                                                                data = load_data()
                                                                                                                                                                                        number = int(message.content)

                                                                                                                                                                                                # Aynı kişi art arda yazamaz
                                                                                                                                                                                                        if message.author.id == data["last_user"]:
                                                                                                                                                                                                                    await message.delete()
                                                                                                                                                                                                                                return

                                                                                                                                                                                                                                        # Doğru sayı mı?
                                                                                                                                                                                                                                                if number != data["current_number"] + 1:
                                                                                                                                                                                                                                                            await message.delete()
                                                                                                                                                                                                                                                                        return

                                                                                                                                                                                                                                                                                # Yeni 30'luk blok kontrolü
                                                                                                                                                                                                                                                                                        if data["current_number"] == 0 or number > data["block_end"]:
                                                                                                                                                                                                                                                                                                    data["block_start"] = number
                                                                                                                                                                                                                                                                                                                data["block_end"] = number + 29
                                                                                                                                                                                                                                                                                                                            data["boom_numbers"] = generate_booms(data["block_start"], data["block_end"])

                                                                                                                                                                                                                                                                                                                                    data["current_number"] = number
                                                                                                                                                                                                                                                                                                                                            data["last_user"] = message.author.id

                                                                                                                                                                                                                                                                                                                                                    save_data(data)

                                                                                                                                                                                                                                                                                                                                                            # Boom kontrolü
                                                                                                                                                                                                                                                                                                                                                                    if number in data["boom_numbers"]:
                                                                                                                                                                                                                                                                                                                                                                                await message.add_reaction("💣")
                                                                                                                                                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                                                                                                                                                    await message.add_reaction("👍")

                                                                                                                                                                                                                                                                                                                                                                                                    async def setup(bot):
                                                                                                                                                                                                                                                                                                                                                                                                        await bot.add_cog(Counting(bot))