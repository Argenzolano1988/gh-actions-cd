# GitHub Actions para equipos chicos: CI/CD sin servidores

GitHub Actions ofrece **CI/CD gratis para repositorios públicos** (y 2,000 minutos/mes para privados). No necesitás servidores ni Jenkins: todo corre en runners de GitHub.

## Qué hace este repo

| Workflow | Dispara en | Qué ejecuta |
|----------|-----------|-------------|
| `ci.yml` | Pull Request a `main` | Test (`pytest`) + Lint (`flake8`) |
| `cd.yml` | Push a `main` | Test → Build Docker → Push a Docker Hub → Deploy |

## Estructura del proyecto

```
.
├── .github/workflows/
│   ├── ci.yml          # CI: test + lint en cada PR
│   └── cd.yml          # CD: build, push, deploy al mergear
├── app/
│   ├── app.py          # API Flask mínima
│   ├── test_app.py     # Tests con pytest
│   ├── requirements.txt
│   └── Dockerfile
└── README.md
```

## Cómo usar esto en tu equipo

### 1. Cloná el repo

```bash
git clone <tu-repo>
cd gh-actions-cd
```

### 2. Probá local

```bash
cd app
pip install -r requirements.txt
pytest
flake8 app.py test_app.py
```

### 3. Configurá los secrets en GitHub

Para que `cd.yml` funcione, necesitás agregar estos secrets en **Settings → Secrets and variables → Actions**:

| Secret | Valor |
|--------|-------|
| `DOCKERHUB_USERNAME` | Tu usuario de Docker Hub |
| `DOCKERHUB_TOKEN` | Token de acceso de Docker Hub |
| `SSH_HOST` | IP del servidor de deploy |
| `SSH_USER` | Usuario SSH |
| `SSH_KEY` | Llave privada SSH |

### 4. Hacé un PR

El workflow `ci.yml` se ejecuta automáticamente. Si los tests pasan y el lint está limpio, mergeá.

### 5. Mergeá a main

El workflow `cd.yml` corre tests, construye la imagen Docker, la publica en Docker Hub y despliega en tu servidor.

## Workflows explicados

### CI (`ci.yml`)

- Dispara en **pull_request** contra `main`
- Dos jobs paralelos: `test` y `lint`
- `test`: instala dependencias y corre `pytest`
- `lint`: corre `flake8` sobre el código

### CD (`cd.yml`)

- Dispara en **push** a `main`
- `build-and-deploy`: un solo job que:
  1. Corre tests
  2. Construye la imagen Docker
  3. Hace push a Docker Hub
  4. Hace deploy vía SSH (placeholder — reemplazar con tu lógica real)

## Personalizalo para tu proyecto

- Cambiá `app/` por el nombre real de tu aplicación
- Reemplazá el placeholder de deploy SSH con Ansible, docker-compose, kubectl, o lo que uses
- Agregá otros jobs: type checking, security scan, integration tests

## Por qué GitHub Actions y no otra cosa

- **Gratis** para repos públicos (2,000 min/mes para privados)
- **Sin infraestructura**: no mantenés servidores de CI
- **Nativo**: ya está integrado, no hay que conectar nada externo
- **Marketplace**: miles de actions reutilizables
- **Matrix builds**: probá contra múltiples versiones de Python, OS, etc. con una línea
