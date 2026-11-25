# Dockerfile Best Practices & Layer Caching

## 1. Instruction Ordering for Cache Maximization
Docker caches each layer until an instruction changes. Subsequent instructions must re-execute:

```dockerfile
# 1. Base OS (Pin major LTS)
FROM node:22-alpine

# 2. Working directory
WORKDIR /app

# 3. System packages (Changes rarely)
RUN apk add --no-cache libc6-compat

# 4. Dependency manifests ONLY (Changes on new packages)
COPY package.json package-lock.json ./

# 5. Dependency install (Cached until lockfile changes; suppress unreviewed lifecycle scripts)
RUN npm ci --ignore-scripts

# 6. Application source code (Changes frequently)
COPY . .

# 7. Build step
RUN npm run build

# 8. Non-root runtime
USER node
```

## 2. Dockerignore Requirements
Always create a `.dockerignore` file alongside the `Dockerfile`:
```text
node_modules
.git
.github
*.log
.env*
.DS_Store
dist
coverage
```

## 3. Container CLI Commands (On CI Runners or Hosts With Docker Installed)
When executing locally on Windows (if Docker CLI is available) or inside CI:
```powershell
# Build with BuildKit enabled
$env:DOCKER_BUILDKIT=1
docker build -t my-app:latest .

# Inspect image layers and size
docker history my-app:latest

# Run with port mapping and env file
docker run --rm -p 8080:8000 --env-file .env.production my-app:latest
```

