# Code-runner image: Python standard library only, no pip installs.
# Runs as a non-root user; docker-compose.yml adds the network/filesystem/
# capability limits that make this a sandbox rather than just a process.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY runner ./runner
RUN useradd --system --no-create-home runner
USER runner
EXPOSE 8001
CMD ["python", "-m", "runner.server"]
