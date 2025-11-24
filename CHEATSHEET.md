# Vibe Coding Toolbox - Cheat Sheet

Quick reference for all commands.

## Installation

```bash
git clone https://github.com/yinzilao/vibe-coding-toolbox.git
cd vibe-coding-toolbox
./install.sh
```

## Main CLI

```bash
vibe <command> [options]
vibe --help
```

## Scaffold Projects

```bash
# List available templates
vibe scaffold --list

# Create projects
vibe scaffold web my-website
vibe scaffold python my-tool
vibe scaffold node my-app
vibe scaffold api my-service
```

## Generate Code

```bash
# Components
vibe generate component react Button
vibe generate component vue Card

# Classes
vibe generate class python MyClass -o src/myclass.py
vibe generate class javascript Service -o src/service.js

# Models
vibe generate model python User
vibe generate model typescript Product

# Tests
vibe generate test python MyFeature
vibe generate test javascript MyComponent

# CRUD
vibe generate crud python Product -o src/repository.py
```

## Initialize Existing Project

```bash
# Add all tooling
vibe init --all

# Add specific tools
vibe init --gitignore
vibe init --docker
vibe init --configs
```

## Development

```bash
# Start dev server
vibe dev -d . -p 8000          # Serve current directory
vibe dev -d ./dist -p 3000     # Serve specific directory
vibe dev -d . -p 8000 -w       # With file watching
```

## Build

```bash
# Auto-detect and build
vibe build

# Supported: Node.js, Python, Maven, Rust, Go
```

## Deploy

```bash
# Docker
vibe deploy --target docker --env prod

# Static site
vibe deploy --target static --env prod

# Heroku
vibe deploy --target heroku
```

## Configuration Templates

```bash
# Copy configs to your project
cp configs/eslint.json .eslintrc.json
cp configs/prettier.json .prettierrc
cp configs/tsconfig.json tsconfig.json

# Copy templates
cp templates/gitignore.template .gitignore
cp templates/dockerfile.template Dockerfile
cp templates/docker-compose.template docker-compose.yml
```

## Direct Tool Usage

```bash
# If not in PATH, use direct paths
python3 tools/scaffold/scaffold.py web my-app
python3 tools/generate/generate.py class python MyClass
python3 tools/dev/dev-server.py -d . -p 8000
bash tools/build/build.sh
bash tools/deploy/deploy.sh --target docker
```

## Common Patterns

### New Web Project
```bash
vibe scaffold web my-site
cd my-site
vibe dev -d . -p 8000 -w
```

### New Python Package
```bash
vibe scaffold python mypackage
cd mypackage
python src/main.py
```

### Generate Component with Test
```bash
vibe generate component react Button -o src/Button.jsx
vibe generate test javascript Button -o tests/Button.test.js
```

### Build and Deploy
```bash
vibe build
vibe deploy --target docker
```

## Tips

- Use `--help` on any command for details
- All generated files are templates - customize freely
- Scripts are in `tools/` directory
- Templates are in `templates/` directory
- Configs are in `configs/` directory
- Examples are in `examples/` directory

## Quick Links

- Full README: `README.md`
- Quick Start: `examples/quick-start.md`
- Workflow Examples: `examples/complete-workflow.md`
- Contributing: `CONTRIBUTING.md`
