# 1. Imagem base correta (Texto puro, sem links)
FROM mcr.microsoft.com/playwright/python:v1.44.0-jammy

# 2. Diretório de trabalho
WORKDIR /app

# 3. Variáveis de ambiente para Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Dependências do sistema (essencial para psycopg2 e pandas no Linux)
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 5. Instalação de dependências do Python
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Instalação do navegador para o Playwright
RUN playwright install chromium --with-deps

# 7. Copia o código
COPY . .

# Comando de exemplo (será sobrescrito pelo docker-compose)
CMD ["python", "main.py"]