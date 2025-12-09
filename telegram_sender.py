"""
Скрипт для отправки текста из файла в приватный Telegram-чат через бота.
"""

import sys
import os
import requests


def send_to_telegram(text, bot_token, chat_id):
    """
    Отправляет текст в Telegram-чат через бота.

    Args:
        text: Текст для отправки
        bot_token: Токен Telegram-бота
        chat_id: ID чата (может быть числовым или строковым для приватных чатов)

    Returns:
        bool: True если отправка успешна, False в противном случае
    """
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    # Разбиваем длинные сообщения на части (лимит Telegram - 4096 символов)
    max_length = 4096
    if len(text) <= max_length:
        messages = [text]
    else:
        messages = [text[i:i+max_length] for i in range(0, len(text), max_length)]

    success_count = 0
    for i, message in enumerate(messages, 1):
        payload = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "HTML"
        }

        try:
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()

            result = response.json()
            if result.get("ok"):
                success_count += 1
                if len(messages) > 1:
                    print(f"Часть {i}/{len(messages)} успешно отправлена в чат {chat_id}")
                else:
                    print(f"Сообщение успешно отправлено в чат {chat_id}")
            else:
                print(f"Ошибка отправки части {i}/{len(messages)}: {result.get('description', 'Неизвестная ошибка')}", file=sys.stderr)
                return False

        except requests.exceptions.RequestException as e:
            print(f"Ошибка при отправке части {i}/{len(messages)}: {str(e)}", file=sys.stderr)
            return False

    return success_count == len(messages)


def read_text_file(file_path):
    """
    Читает текст из файла.

    Args:
        file_path: Путь к файлу

    Returns:
        str: Содержимое файла
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл {file_path} не найден", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка при чтении файла: {str(e)}", file=sys.stderr)
        sys.exit(1)


def main():
    """Основная функция."""
    # Получение параметров из переменных окружения или аргументов командной строки
    if len(sys.argv) < 2:
        print("Использование: python telegram_sender.py <путь_к_файлу.txt> [BOT_TOKEN] [CHAT_ID]")
        print("\nИли установите переменные окружения:")
        print("  TELEGRAM_BOT_TOKEN - токен бота")
        print("  TELEGRAM_CHAT_ID - ID чата")
        print("\nПример:")
        print("  python telegram_sender.py message.txt")
        print("  python telegram_sender.py message.txt YOUR_BOT_TOKEN YOUR_CHAT_ID")
        sys.exit(1)

    file_path = sys.argv[1]

    # Получение токена бота
    if len(sys.argv) > 2:
        bot_token = sys.argv[2]
    else:
        bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        if not bot_token:
            print("Ошибка: не указан токен бота", file=sys.stderr)
            print("Укажите токен как аргумент или установите переменную окружения TELEGRAM_BOT_TOKEN", file=sys.stderr)
            sys.exit(1)

    # Получение ID чата
    if len(sys.argv) > 3:
        chat_id = sys.argv[3]
    else:
        chat_id = os.getenv("TELEGRAM_CHAT_ID")
        if not chat_id:
            print("Ошибка: не указан ID чата", file=sys.stderr)
            print("Укажите ID чата как аргумент или установите переменную окружения TELEGRAM_CHAT_ID", file=sys.stderr)
            sys.exit(1)

    # Чтение текста из файла
    text = read_text_file(file_path)

    if not text.strip():
        print("Предупреждение: файл пуст", file=sys.stderr)
        sys.exit(1)

    # Отправка в Telegram
    success = send_to_telegram(text, bot_token, chat_id)

    if success:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()

