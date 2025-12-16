import sys
import dns.resolver

def check_email_domain(email):
    """
    Проверяет наличие MX-записей для домена email адреса.
    Возвращает статус проверки.
    """
    try:
        if '@' not in email:
            return "некорректный формат email"
        
        domain = email.split('@')[1].strip()
        
        # Пытаемся найти MX записи
        try:
            dns.resolver.resolve(domain, 'MX')
            return "домен валиден"
        except dns.resolver.NoAnswer:
            return "MX-записи отсутствуют или некорректны"
        except dns.resolver.NXDOMAIN:
            return "домен отсутствует"
        except dns.resolver.NoNameservers:
             return "MX-записи отсутствуют или некорректны" # DNS сервера не отвечают или сломаны
        except dns.exception.Timeout:
            return "ошибка: тайм-аут DNS запроса"
            
    except Exception as e:
        return f"ошибка: {str(e)}"

def main():
    # Имя файла с email-адресами по умолчанию
    input_file = 'emails.txt'
    
    # Можно передать имя файла через аргументы командной строки
    if len(sys.argv) > 1:
        input_file = sys.argv[1]

    print(f"Проверка адресов из файла: {input_file}")
    print("-" * 40)

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            emails = [line.strip() for line in f if line.strip()]
            
        if not emails:
            print("Файл пуст.")
            return

        for email in emails:
            status = check_email_domain(email)
            print(f"{email}: {status}")

    except FileNotFoundError:
        print(f"Файл {input_file} не найден. Пожалуйста, создайте его и добавьте email адреса.")
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")

if __name__ == "__main__":
    main()
