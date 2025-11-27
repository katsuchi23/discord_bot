#!/usr/bin/env python3
import os
import asyncio
import discord
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from discord.ext import commands
from dotenv import load_dotenv

class DiscordBotNode(Node):
    def __init__(self):
        super().__init__('discord_bot_node')
        self.pub = self.create_publisher(String, '/rarity', 10)
        self.get_logger().info('DiscordBotNode started.')

        # Discord setup
        load_dotenv()
        token = os.getenv("DISCORD_TOKEN")
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.messages = True

        self.bot = commands.Bot(command_prefix="!", intents=intents)
        self.TARGET_CHANNEL_ID = 874445817178644550

        # attach async setup_hook
        self.bot.setup_hook = self.setup_hook

        @self.bot.event
        async def on_ready():
            self.get_logger().info(f"✅ Logged in as {self.bot.user}")

        @self.bot.event
        async def on_message(message: discord.Message):
            if message.channel.id != self.TARGET_CHANNEL_ID:
                return

            rarity = None
            if message.author.id == 664508672713424926:
                try:
                    msg = message.embeds[0].footer.text.split(" ")
                    rarity = msg[0].lower()
                    
                    if rarity == "you":
                        rarity = message.embeds[0].image.url
                        self.get_logger().info(f"🧠 Captcha detected! Image URL: {rarity}")
                        
                except Exception as e:
                    self.get_logger().error(f"Error occurred while retrieving rarity: {e}")
                    pass

            elif message.author.id == 833428629705719828:
                rarity = "continue"

            if rarity:
                ros_msg = String()
                ros_msg.data = rarity
                self.pub.publish(ros_msg)
                self.get_logger().info(f"Published rarity: {rarity}")

            await self.bot.process_commands(message)

        # Run Discord bot
        self.bot.run(token)

    async def setup_hook(self):
        """This runs in Discord's async context (safe to create tasks)."""
        self.get_logger().info("🔄 setup_hook called, starting ROS spinner task")
        asyncio.create_task(self.spin_ros_async())

    async def spin_ros_async(self):
        """Periodically allow ROS callbacks to process."""
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.05)
            await asyncio.sleep(0.05)


def main():
    rclpy.init()
    DiscordBotNode()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
