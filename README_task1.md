# Инструкция по запуску скрипта проверки email-доменов

## Требования

- Python 3.6 или выше
- Библиотека `dnspython`

## Установка зависимостей

```bash
pip install dnspython
```

## Использование

### Вариант 1: Передача email-адресов как аргументов командной строки

```bash
python email_checker.py email1@example.com email2@test.com email3@domain.org
```

### Вариант 2: Чтение из файла

Создайте файл `emails.txt` со списком email-адресов (по одному на строку):

```
user1@example.com
user2@test.com
user3@domain.org
```

Запустите скрипт:

```bash
python email_checker.py -f emails.txt
```

### Вариант 3: Чтение из stdin

```bash
python email_checker.py
```

Затем введите email-адреса по одному на строку. Для завершения ввода:
- **Windows**: Нажмите Enter на пустой строке (или Ctrl+Z затем Enter)
- **Linux/Mac**: Нажмите Ctrl+D

**Пример использования:**
```
Введите email-адреса (по одному на строку, Ctrl+Z затем Enter для завершения):
Или введите пустую строку для завершения ввода
test@example.com
test@gmail.com
[нажмите Enter на пустой строке]
```

## Пример вывода

```
user1@example.com: домен валиден
user2@nonexistent-domain-12345.com: домен отсутствует
user3@example.org: домен валиден
invalid-email: некорректный формат email
```

## Описание статусов

- **"домен валиден"** - домен существует и имеет корректные MX-записи
- **"домен отсутствует"** - домен не существует (NXDOMAIN)
- **"MX-записи отсутствуют или некорректны"** - домен существует, но MX-записи отсутствуют или недоступны

