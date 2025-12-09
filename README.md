# Polza_task

## Описание
 Задание на Python 3.10:
1. Проверка email-доменов.
2. Мини-интеграция с Telegram.
3. Архитектурная задача.

## Установка

### 1. Клонирование репозитория

```bash
git clone git@github.com:zsv28/Polza_task.git
```

### 2. Настройка проекта
#### Создание виртульного окружения:
```bash
python -m venv venv
source venv/bin/activate  # для Linux/MacOS
venv\Scripts\activate  # для Windows
```
#### Установка зависимостей:

```bash
cd Polza_task
pip install -r requirements.txt
```

## Использование
### 1. Проверка email-доменов:
```bash
python check_email.py
```
### 2. Мини-интеграция с Telegram:

- Вставить свой ```bot_token``` и ```chat_id``` в код
- Создать файл ```message.txt``` рядом со скриптом
и положить туда нужный текст
- Запуск:
```bash
python message_tg.py
   ```

### 3. Архитектурная задача
- Описание находится в файле ```email_architecture.md```