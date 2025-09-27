FROM golang:1.21-alpine

# Установка XRay и Python
RUN apk add --no-cache curl bash unzip python3 py3-pip && \
    curl -L https://github.com/XTLS/Xray-core/releases/latest/download/xray-linux-64.zip -o xray.zip && \
    unzip xray.zip -d /usr/local/bin && \
    chmod +x /usr/local/bin/xray

# Копия конфига и скрипта
COPY config.json /usr/local/etc/xray/config.json
COPY generate_key.py /app/generate_key.py
COPY requirements.txt /app/requirements.txt

# Установка Python-зависимостей
RUN pip3 install -r /app/requirements.txt

# Открытие порта
EXPOSE 8443

# Запуск: XRay + скрипт для генерации ключа
CMD ["sh", "-c", "xray -c /usr/local/etc/xray/config.json & python3 /app/generate_key.py"]