# Тестовое задание

Это репозиторий с выполненным тестовым заданием.

## Структура файлов

1.  `email_checker.py` - Скрипт проверки email доменов (Задача 1).
2.  `telegram_sender.py` - Скрипт отправки сообщений в Telegram (Задача 2).
3.  `architecture.md` - Описание архитектуры рассылки (Задача 3).
4.  `emails.txt` - Пример списка email адресов.
5.  `message.txt` - Пример текста сообщения.

## Инструкция по запуску

### Предварительная подготовка

Установите необходимые библиотеки:

```POWERSHELL
pip install dnspython requests python-dotenv
```

### Задача 1: Проверка Email

Запустите скрипт проверки:

```POWERSHELL
python email_checker.py
```

Вы можете указать свой файл со списком адресов:

```POWERSHELL
python email_checker.py my_list.txt
```

### Задача 2: Отправка в Telegram

1.  Скопируйте файл `.env.example` в `.env`:
    POWERSHELL
    copy .env.example .env
    
2.  Откройте файл `.env`.
3.  Заполните `TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID`(предварительно нужно создать бота в Telegram и начать с ним чат).
4.  Запустите скрипт:

POWERSHELL
python telegram_sender.py


Текст сообщения берется из файла `message.txt`.

### Задача 3: Архитектура

Откройте файл `architecture.md` любым текстовым редактором или просмотрщиком Markdown.
