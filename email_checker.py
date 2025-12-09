"""
Скрипт для проверки email-доменов на наличие MX-записей.
Принимает список email-адресов и проверяет наличие MX-записей для каждого домена.
"""

import sys
import dns.resolver
import dns.exception


def extract_domain(email):
    """Извлекает домен из email-адреса."""
    if '@' not in email:
        return None
    return email.split('@')[1].strip()


def check_mx_records(domain):
    """
    Проверяет наличие MX-записей для домена.

    Returns:
        str: Статус проверки
    """
    try:
        # Проверка MX-записей
        mx_records = dns.resolver.resolve(domain, 'MX')

        if mx_records and len(mx_records) > 0:
            return "домен валиден"
        else:
            return "MX-записи отсутствуют или некорректны"

    except dns.resolver.NXDOMAIN:
        return "домен отсутствует"
    except dns.resolver.NoAnswer:
        return "MX-записи отсутствуют или некорректны"
    except dns.resolver.Timeout:
        return "MX-записи отсутствуют или некорректны"
    except dns.exception.DNSException:
        return "MX-записи отсутствуют или некорректны"
    except Exception as e:
        return f"Ошибка при проверке: {str(e)}"


def main():
    """Основная функция."""
    emails = []

    # Чтение email-адресов из аргументов командной строки или stdin
    if len(sys.argv) > 1:
        # Если передан файл как аргумент
        if sys.argv[1] == '-f' and len(sys.argv) > 2:
            try:
                with open(sys.argv[2], 'r', encoding='utf-8') as f:
                    emails = [line.strip() for line in f if line.strip()]
            except FileNotFoundError:
                print(f"Ошибка: файл {sys.argv[2]} не найден", file=sys.stderr)
                sys.exit(1)
        else:
            # Email-адреса переданы как аргументы
            emails = sys.argv[1:]
    else:
        # Чтение из stdin
        import platform
        is_windows = platform.system() == "Windows"
        eof_hint = "Ctrl+Z затем Enter" if is_windows else "Ctrl+D"
        print(f"Введите email-адреса (по одному на строку, {eof_hint} для завершения):")
        print("Или введите пустую строку для завершения ввода")
        
        try:
            emails = []
            while True:
                try:
                    line = input().strip()
                    if not line:  # Пустая строка - завершение ввода
                        break
                    emails.append(line)
                except EOFError:
                    # EOF достигнут (Ctrl+D на Linux/Mac или Ctrl+Z на Windows)
                    break
                except KeyboardInterrupt:
                    print("\nПрервано пользователем", file=sys.stderr)
                    sys.exit(1)
        except KeyboardInterrupt:
            print("\nПрервано пользователем", file=sys.stderr)
            sys.exit(1)

    if not emails:
        print("Ошибка: не указаны email-адреса для проверки", file=sys.stderr)
        print("Использование: python email_checker.py email1@example.com email2@example.com")
        print("Или: python email_checker.py -f emails.txt")
        sys.exit(1)

    # Проверка каждого email-адреса
    for email in emails:
        domain = extract_domain(email)
        if not domain:
            print(f"{email}: некорректный формат email")
            continue

        status = check_mx_records(domain)
        print(f"{email}: {status}")


if __name__ == "__main__":
    main()

