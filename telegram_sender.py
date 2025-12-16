import requests
import sys
import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# ==========================================
# НАСТРОЙКИ
# ==========================================
# Получите токен у @BotFather в Telegram
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Получите ваш chat_id (например через бота @userinfobot)
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
# ==========================================

def send_telegram_message(text):
    """
    Отправляет текстовое сообщение в Telegram чат.
    """
    if BOT_TOKEN == "ВАШ_ТОКЕН_ЗДЕСЬ" or CHAT_ID == "ВАШ_CHAT_ID_ЗДЕСЬ":
        print("ОШИБКА: Вы не указали BOT_TOKEN или CHAT_ID в файле telegram_sender.py")
        return False

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown" # Или 'HTML'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status() # Вызовет ошибку, если код ответа не 200
        print("✅ Сообщение успешно отправлено!")
        return True
    except requests.exceptions.HTTPError as err:
        print(f"❌ Ошибка HTTP: {err}")
        print(f"Ответ сервера: {response.text}")
        return False
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
        return False

def main():
    # Файл с сообщением по умолчанию
    input_file = 'message.txt'
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    print(f"Чтение сообщения из файла: {input_file}")

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            message_text = f.read().strip()
            
        if not message_text:
            print("⚠️ Файл сообщения пуст.")
            return

        print(f"Текст сообщения: {message_text[:50]}...")
        send_telegram_message(message_text)

    except FileNotFoundError:
        print(f"❌ Файл {input_file} не найден.")
    except Exception as e:
        print(f"❌ Ошибка при чтении файла: {e}")

if __name__ == "__main__":
    main()
