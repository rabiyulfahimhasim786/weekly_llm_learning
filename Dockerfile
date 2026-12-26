# Builds the capstone into one image. Keys are passed in when it runs, never stored in the image.
FROM python:3.13-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 HOST=0.0.0.0 PORT=8000
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY aikit aikit
COPY capstone capstone
COPY data data
# Download the embedding model now, so the container starts quickly.
RUN python -c "from aikit.embeddings import get_embedder; get_embedder()" \
    && useradd --create-home app && chown -R app /app
USER app
EXPOSE 8000
CMD ["python", "-m", "capstone.run"]
