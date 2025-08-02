import telebot
import json
import logging

def load_telegram_config(api_keys_path="api-keys.json") -> dict:
    if api_keys_path is None:
        api_keys_path = "api-keys.json"
    try:
      api_keys = json.load(open(api_keys_path))
      return api_keys['telegram']
    except Exception as e:
        raise Exception(f"error loading api keys file {api_keys_path} {e}")

logging.basicConfig(
    format="%(asctime)s %(levelname)-8s %(message)s",
    level=logging.INFO,
    datefmt="%Y-%m-%dT%H:%M:%S",
)

config = load_telegram_config()

if config['bot_api_key'] != '':
    bot = telebot.TeleBot(config['bot_api_key'], parse_mode=None) # You can set parse_mode by default. HTML or MARKDOWN
else:
    bot = None

def notify(message: str, chat_id: str = config['self_chat_id']) -> None:
    if bot is None: return

    try:
        bot.send_message(chat_id, message)
        logging.info(f'telegram message sent to chat {chat_id}')
    except:
        pass

if __name__ == '__main__':
    bot.send_message(config['self_chat_id'], 'Hello from passivbot!')
