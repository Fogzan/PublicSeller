# Этап 1: Сборка Vue приложения
FROM node:18-alpine as vue-builder

WORKDIR /app
COPY frontend/package*.json ./
RUN npm install

# Устанавливаем полифиллы для crypto
RUN npm install -D @types/node --save-exact

COPY frontend .
RUN npm run build


# Этап 2: Сборка Python приложений
FROM python:3.10-alpine as main-build

RUN apk add --no-cache \
    nginx \
    supervisor \
    python3 \
    py3-pip

WORKDIR /app

COPY requirements.txt .
COPY static static

# Создаем виртуальное окружение
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN pip install --no-cache-dir -r requirements.txt
COPY bot.py .
COPY main.py .

# Копируем собранный Vue из первого этапа
COPY --from=vue-builder /app/dist /usr/share/nginx/html

# Копируем конфиг Nginx
RUN mkdir -p /run/nginx
# COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY nginx.conf /etc/nginx/nginx.conf

# Копируем скрипт для запуска всех сервисов
COPY start_services.sh /start_services.sh
RUN chmod +x /start_services.sh

CMD ["/start_services.sh"]