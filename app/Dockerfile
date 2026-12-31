FROM python:3.12-alpine

# Install available Alpine security updates.
RUN apk update && \
    apk upgrade --no-cache

# Set application working directory.
WORKDIR /app

# Python environment settings.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=5000

# Install Python dependencies.
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code.
COPY app.py .

# Create a non-root application user.
RUN addgroup -S appgroup && \
    adduser -S -D -H -G appgroup appuser && \
    chown -R appuser:appgroup /app
# Run application without root privileges.
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
