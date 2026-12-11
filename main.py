  import os
  import discord
  from discord.ext import commands

  TOKEN = os.getenv("DISCORD_TOKEN")
  GAME_NAME = "Roblox"

  bot = commands.Bot(command_prefix="!", self_bot=True)

  @bot.event
  async def on_ready():
      print(f"Logged in as: {bot.user.name}")
      activity = discord.Game(name=GAME_NAME)
      await bot.change_presence(status=discord.Status.online, activity=activity)
      print(f"Success! Now playing {GAME_NAME} 24/7")

  if __name__ == "__main__":
      if not TOKEN:
          print("Error: DISCORD_TOKEN not found!")
          exit(1)
      bot.run(TOKEN, reconnect=True)
  
