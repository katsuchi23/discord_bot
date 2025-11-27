# Discord Bot with ROS2 Integration

A Discord bot that integrates with ROS2 to automate Pokemon catching based on rarity detection from Discord messages.

## Features

- **Discord Message Monitoring**: Listens to specific Discord channels for Pokemon spawn messages
- **Rarity Detection**: Automatically detects Pokemon rarity from Discord embeds
- **ROS2 Integration**: Publishes rarity information to ROS2 topics for automation
- **Automated Clicking**: Uses PyAutoGUI to automate ball selection and catching
- **Captcha Detection**: Identifies and saves captcha images for manual solving

## Project Structure

```
discord_bot/
├── agent.py           # ROS2 node that handles automation (clicking, ball selection)
├── msg_retriever.py   # Discord bot that retrieves messages and publishes to ROS2
├── data_sharing.py    # Helper script for testing rarity mapping
├── .env               # Environment variables (not tracked in git)
├── .env.example       # Example environment configuration
└── README.md          # This file
```

## Prerequisites

- Python 3.10+
- ROS2 (Robot Operating System 2)
- Discord Bot Token

## Installation

1. **Clone the repository**
   ```bash
   cd /home/rey/random_projects/discord_bot
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv discord_bot
   source discord_bot/bin/activate
   ```

3. **Install required packages**
   ```bash
   pip install discord.py python-dotenv pyautogui requests
   pip install rclpy std-msgs  # ROS2 packages
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Discord bot token:
   ```
   DISCORD_TOKEN=your_actual_discord_bot_token_here
   ```

## Configuration

### Discord Bot Setup

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application
3. Go to the "Bot" section and create a bot
4. Enable the following Privileged Gateway Intents:
   - Message Content Intent
   - Server Members Intent
   - Presence Intent
5. Copy your bot token and add it to `.env`
6. Invite the bot to your server using OAuth2 URL Generator

### Bot Configuration

Edit the configuration in `msg_retriever.py`:
- `TARGET_CHANNEL_ID`: Set to your target Discord channel ID (default: `874445817178644550`)

Edit coordinates in `agent.py` if needed:
```python
self.coordinate = {
    'pokeball': (1625, 1430),
    'greatball': (1700, 1430),
    # ... adjust based on your screen resolution
}
```

## Usage

### Running the Bot

1. **Start the ROS2 environment** (if not already running)
   ```bash
   source /opt/ros/<your-ros2-distro>/setup.bash
   ```

2. **Run the Discord bot node** (in one terminal)
   ```bash
   source discord_bot/bin/activate
   python3 msg_retriever.py
   ```

3. **Run the automation node** (in another terminal)
   ```bash
   source discord_bot/bin/activate
   python3 agent.py
   ```

The bot will:
- Monitor the configured Discord channel
- Detect Pokemon rarity from embeds
- Publish rarity to `/rarity` ROS2 topic
- Automatically select and throw the appropriate Pokeball

## Rarity to Ball Mapping

| Rarity      | Ball Used    |
|-------------|--------------|
| Common      | Pokeball     |
| Uncommon    | Pokeball     |
| Rare        | Greatball    |
| Super       | Greatball    |
| Super Rare  | Greatball    |
| Legendary   | Premierball  |
| Shiny       | Masterball   |

## Troubleshooting

- **Bot not responding**: Check that your `DISCORD_TOKEN` is correct in `.env`
- **ROS2 errors**: Ensure ROS2 is properly installed and sourced
- **Clicking not working**: Adjust coordinates in `agent.py` based on your screen resolution
- **Permission errors**: Make sure the bot has appropriate permissions in your Discord server

## Security Notes

- Never commit your `.env` file to version control
- Keep your Discord bot token secure
- Be cautious when automating Discord interactions (may violate ToS)

## License

This project is for educational purposes only.
