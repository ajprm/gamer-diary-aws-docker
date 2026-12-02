# Use uma imagem base oficial do Python
FROM python:3.9-slim

# Defina o diretório de trabalho dentro do container
WORKDIR /app

# Copie o arquivo da aplicação para dentro do container
COPY app.py .

# Instale as dependências necessárias (Flask e Flask-CORS)
RUN pip install Flask Flask-CORS

# Exponha a porta que a aplicação vai usar
EXPOSE 25000

# Comando para iniciar a aplicação quando o container rodar
CMD ["python", "app.py"]