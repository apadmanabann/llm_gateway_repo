# Docker Deployment Guide

This guide explains how to build and run the LLM Gateway using Docker.

## Table of Contents

- [Quick Start](#quick-start)
- [Production Deployment](#production-deployment)
- [Development Mode](#development-mode)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Production mode
docker-compose up -d

# Development mode with hot-reload
docker-compose -f docker-compose.dev.yml up
```

### Using Docker CLI

```bash
# Build the image
docker build -t llm-gateway:latest .

# Run the container
docker run -d \
  --name llm-gateway \
  -p 8000:8000 \
  -v $(pwd)/config:/app/config:ro \
  llm-gateway:latest
```

## Production Deployment

### Building the Production Image

```bash
docker build -t llm-gateway:1.0.0 -f Dockerfile .
```

### Running in Production

```bash
docker-compose up -d
```

This will:
- Build an optimized multi-stage Docker image
- Run as a non-root user for security
- Mount the config directory (read-only)
- Enable health checks
- Auto-restart on failure

### Health Check

The container includes a built-in health check:

```bash
# Check container health
docker ps

# Check health endpoint directly
curl http://localhost:8000/health
```

### Viewing Logs

```bash
# View logs
docker-compose logs -f llm-gateway

# Or with Docker CLI
docker logs -f llm-gateway
```

## Development Mode

For active development with hot-reload enabled:

```bash
# Start development container
docker-compose -f docker-compose.dev.yml up

# Or rebuild and start
docker-compose -f docker-compose.dev.yml up --build
```

Development mode features:
- **Hot-reload**: Code changes are automatically detected
- **Volume mounts**: Your local code is mounted into the container
- **Dev dependencies**: Includes pytest, httpx, and other dev tools
- **Debug mode**: Full stack traces and verbose logging

### Running Tests in Development Container

```bash
# Execute tests inside the container
docker-compose -f docker-compose.dev.yml exec llm-gateway-dev pytest tests/

# Or enter the container shell
docker-compose -f docker-compose.dev.yml exec llm-gateway-dev bash
```

## Configuration

### Environment Variables

You can customize the gateway using environment variables:

```yaml
# In docker-compose.yml
environment:
  - PORT=8000
  - PYTHONUNBUFFERED=1
  - LITELLM_LOG=INFO
  # Add your API keys here or use .env file
  # - OPENAI_API_KEY=${OPENAI_API_KEY}
```

### Using .env File

Create a `.env` file in the project root:

```bash
# .env
PORT=8000
LITELLM_LOG=INFO
OPENAI_API_KEY=your_api_key_here
```

Then reference it in docker-compose.yml:

```yaml
services:
  llm-gateway:
    env_file:
      - .env
```

### Custom Configuration

The `config/models.yaml` file is mounted into the container. Modify it to add or change model configurations:

```yaml
# config/models.yaml
model_list:
  - model_name: your-custom-model
    litellm_params:
      model: 'openai/your-model'
      api_base: https://your-api-endpoint.com
      api_key: "your-key"
```

Restart the container to apply changes:

```bash
docker-compose restart
```

## Troubleshooting

### Container Won't Start

Check the logs:
```bash
docker-compose logs llm-gateway
```

### Port Already in Use

Change the host port in docker-compose.yml:
```yaml
ports:
  - "8080:8000"  # Use port 8080 on host instead
```

### Permission Issues

The container runs as a non-root user (UID 1000). If you encounter permission issues:

```bash
# Fix ownership on host
sudo chown -R 1000:1000 config/
```

### Health Check Failures

Check if the application is responding:
```bash
docker-compose exec llm-gateway curl http://localhost:8000/health
```

### Rebuilding the Image

If you've made changes to dependencies or Dockerfile:

```bash
# Rebuild and restart
docker-compose up -d --build

# Or force rebuild
docker-compose build --no-cache
docker-compose up -d
```

### Accessing Container Shell

```bash
# Production container
docker-compose exec llm-gateway bash

# Development container
docker-compose -f docker-compose.dev.yml exec llm-gateway-dev bash
```

## Docker Commands Reference

```bash
# Build
docker build -t llm-gateway:latest .

# Run detached
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart

# Remove everything (including volumes)
docker-compose down -v

# Check resource usage
docker stats llm-gateway

# Inspect container
docker inspect llm-gateway

# Execute command in container
docker-compose exec llm-gateway <command>
```

## Advanced Configuration

### Custom Network

```yaml
networks:
  llm-gateway-network:
    driver: bridge
    ipam:
      config:
        - subnet: 172.28.0.0/16
```

### Resource Limits

```yaml
services:
  llm-gateway:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          cpus: '1'
          memory: 2G
```

### Multiple Instances with Load Balancer

```yaml
services:
  llm-gateway:
    scale: 3
  
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    depends_on:
      - llm-gateway
```

## Production Best Practices

1. **Use specific version tags** instead of `latest`
2. **Set resource limits** to prevent resource exhaustion
3. **Use secrets management** for API keys (Docker secrets, Kubernetes secrets, etc.)
4. **Enable health checks** for automatic recovery
5. **Use read-only volumes** where possible
6. **Run as non-root user** (already configured)
7. **Implement proper logging** and monitoring
8. **Regular security updates** - rebuild images periodically

## API Endpoints

Once running, access the API at:

- **Health Check**: http://localhost:8000/health
- **API Documentation**: http://localhost:8000/docs
- **OpenAI Compatible**: http://localhost:8000/v1/chat/completions
- **Custom Chat**: http://localhost:8000/chat

## Support

For issues or questions:
1. Check the main README.md
2. Review application logs
3. Verify configuration in config/models.yaml
4. Test health endpoint

