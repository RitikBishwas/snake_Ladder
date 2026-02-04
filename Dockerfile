FROM python:3.12-slim

# Prevents Python from writing .pyc files and buffering stdout
# ENV PYTHONDONTWRITEBYTECODE=1 \
#     PYTHONUNBUFFERED=1

WORKDIR /app

# Install system deps (optional, kept minimal)
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     ca-certificates && rm -rf /var/lib/apt/lists/*

# Copy and install Python deps
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy source and configs
COPY snake_ladder ./snake_ladder
COPY main.py ./
COPY configs ./configs

# Default config path (can be overridden at runtime)
ENV GAME_CONFIG=configs/sample_config.json

# Default command runs the game with configurable path
# Use shell-form CMD to allow ${GAME_CONFIG} expansion
CMD python main.py --config ${GAME_CONFIG}