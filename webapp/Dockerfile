# образ Python
FROM python:3.11-slim

# рабочая директория
WORKDIR /app

# копируем requirements.txt (для кэширования слоёв)
COPY requirements.txt .

# зависимости
RUN pip install --no-cache-dir -r requirements.txt

# копируем остальной код
COPY app.py .

# открываем порт
EXPOSE 5000

# запуск приложения
CMD ["python", "app.py"]
