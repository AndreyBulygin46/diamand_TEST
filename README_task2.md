# Инструкция по запуску скрипта отправки в Telegram

## Требования

- Python 3.6 или выше
- Библиотека `requests`

## Установка зависимостей

```bash
pip install requests
```

## Подготовка

### 1. Создание Telegram-бота

1. Откройте Telegram и найдите бота [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Следуйте инструкциям и получите токен бота (например: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 2. Получение ID чата

Для приватного чата:

1. Добавьте бота в ваш приватный чат
2. Отправьте любое сообщение в чат
3. Откройте в браузере: `https://api.telegram.org/bot<ВАШ_ТОКЕН>/getUpdates`
4. Найдите в ответе поле `"chat":{"id":123456789}` - это и есть ID чата

Или используйте бота [@userinfobot](https://t.me/userinfobot) для получения вашего личного chat_id.

## Использование

### Вариант 1: С переменными окружения (рекомендуется)

**Windows (PowerShell):**
```powershell
$env:TELEGRAM_BOT_TOKEN="ваш_токен_бота"
$env:TELEGRAM_CHAT_ID="ваш_chat_id"
python telegram_sender.py message.txt
```

**Windows (CMD):**
```cmd
set TELEGRAM_BOT_TOKEN=ваш_токен_бота
set TELEGRAM_CHAT_ID=ваш_chat_id
python telegram_sender.py message.txt
```

**Linux/Mac:**
```bash
export TELEGRAM_BOT_TOKEN="ваш_токен_бота"
export TELEGRAM_CHAT_ID="ваш_chat_id"
python telegram_sender.py message.txt
```

### Вариант 2: С аргументами командной строки

```bash
python telegram_sender.py message.txt YOUR_BOT_TOKEN YOUR_CHAT_ID
```

## Пример

1. Создайте файл `message.txt` с текстом:
```
Привет! Это тестовое сообщение из файла.
```

2. Запустите скрипт:
```bash
python telegram_sender.py message.txt YOUR_BOT_TOKEN YOUR_CHAT_ID
```

3. Проверьте ваш Telegram-чат - сообщение должно быть доставлено.

## Примечания

- Скрипт автоматически разбивает длинные сообщения (более 4096 символов) на части
- Убедитесь, что бот добавлен в чат и имеет права на отправку сообщений
- Для приватных чатов используйте числовой chat_id (может быть отрицательным для групп)

