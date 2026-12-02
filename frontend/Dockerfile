# Use uma imagem base oficial do Python
FROM python:3.9-slim

# Defina o diretório de trabalho dentro do container
WORKDIR /app

# Copie todos os arquivos do frontend para dentro do container
COPY . .

# Install dependencies (Flask + requests for the proxy)
RUN pip install Flask requests

# Exponha a porta 8080
EXPOSE 8080

# Comando para iniciar a aplicação
CMD ["python", "app.py"]