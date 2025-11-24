# Vibe Coding Toolbox 🚀

A comprehensive collection of tools for **vibe coding** - from scratch to deployable apps. Build fast, ship faster.

## What is Vibe Coding?

Vibe coding is about rapid, intuitive development that gets you from idea to working application quickly. This toolbox provides everything you need to maintain momentum and focus on what matters: building great software.

## Features

- 🏗️ **Project Scaffolding** - Quickly bootstrap new projects with best practices
- 🎨 **Code Generation** - Generate components, classes, tests, and more
- 🔧 **Development Tools** - Local dev server with file watching
- 📦 **Build Scripts** - Universal build tool that detects your project type
- 🚀 **Deployment Helpers** - Deploy to Docker, static hosting, or cloud platforms
- 📝 **Templates & Configs** - Ready-to-use configuration files
- 📚 **Examples** - Learn by doing with practical examples

## Quick Start

### Scaffold a New Project

```bash
# Create a web application
python3 tools/scaffold/scaffold.py web my-app

# Create a Python project
python3 tools/scaffold/scaffold.py python my-tool

# Create a Node.js app
python3 tools/scaffold/scaffold.py node my-service

# Create a REST API
python3 tools/scaffold/scaffold.py api my-api
```

### Generate Code

```bash
# Generate a React component
python3 tools/generate/generate.py component react Button

# Generate a Python class
python3 tools/generate/generate.py class python UserService -o src/user_service.py

# Generate test files
python3 tools/generate/generate.py test javascript MyComponent -o tests/my-component.test.js

# Generate CRUD repository
python3 tools/generate/generate.py crud python Product -o src/repository.py
```

### Initialize Existing Projects

```bash
# Add vibe tooling to an existing project
bash tools/init/init.sh --all
bash tools/init/init.sh --gitignore --docker
bash tools/init/init.sh --configs
```

### Development Server

```bash
# Start dev server with file watching
python3 tools/dev/dev-server.py -d ./my-app -p 8000 -w
```

### Build & Deploy

```bash
# Universal build script (auto-detects project type)
bash tools/build/build.sh

# Deploy with Docker
bash tools/deploy/deploy.sh --target docker --env prod

# Deploy static site
bash tools/deploy/deploy.sh --target static
```

## Tools Overview

### 📁 Scaffold Tool (`tools/scaffold/`)

Bootstrap complete project structures:
- **Web**: HTML/CSS/JavaScript starter
- **Python**: Package with tests and setup
- **Node.js**: NPM package structure
- **API**: REST API server

```bash
python3 tools/scaffold/scaffold.py [type] [name] [-o output_dir]
python3 tools/scaffold/scaffold.py --list  # Show all templates
```

### ⚙️ Generate Tool (`tools/generate/`)

Generate common code patterns:
- **Components**: React, Vue
- **Classes**: Python, JavaScript, Java
- **Models**: Python dataclasses, TypeScript interfaces
- **Tests**: unittest, Jest
- **CRUD**: Repository pattern implementations

```bash
python3 tools/generate/generate.py [type] [language] [name] [-o output_file]
```

### 🎯 Init Tool (`tools/init/`)

Add vibe tooling to existing projects:
- `.gitignore` from template
- Docker configuration
- ESLint, Prettier, TypeScript configs

```bash
bash tools/init/init.sh [--gitignore] [--docker] [--configs] [--all]
```

### 🖥️ Dev Server (`tools/dev/`)

Lightweight development server:
- Static file serving
- File watching (with `-w` flag)
- No-cache headers for development
- Works with any static site

```bash
python3 tools/dev/dev-server.py [-d directory] [-p port] [-w]
```

### 🔨 Build Tool (`tools/build/`)

Universal build script that auto-detects:
- Node.js (npm)
- Python (pip, setup.py)
- Maven (Java)
- Cargo (Rust)
- Go modules

```bash
bash tools/build/build.sh
```

### 🚀 Deploy Tool (`tools/deploy/`)

Deployment helpers for:
- **Docker**: Build images
- **Static**: Netlify, Vercel, GitHub Pages
- **Heroku**: Cloud deployment

```bash
bash tools/deploy/deploy.sh --target [docker|static|heroku] --env [dev|staging|prod]
```

## Configuration Files

Pre-configured settings for common tools in `configs/`:
- `eslint.json` - JavaScript/TypeScript linting
- `prettier.json` - Code formatting
- `tsconfig.json` - TypeScript configuration

## Templates

Ready-to-use templates in `templates/`:
- `.gitignore` - Common ignore patterns
- `Dockerfile` - Container configuration
- `docker-compose.yml` - Multi-container setup

## Examples

Check out `examples/quick-start.md` for a complete walkthrough!

## Project Structure

```
vibe-coding-toolbox/
├── tools/
│   ├── scaffold/      # Project scaffolding
│   ├── generate/      # Code generation
│   ├── init/         # Initialize existing projects
│   ├── dev/          # Development server
│   ├── build/        # Build scripts
│   └── deploy/       # Deployment helpers
├── templates/        # Configuration templates
├── configs/         # Tool configurations
├── examples/        # Usage examples
├── vibe             # Main CLI entry point
├── install.sh       # Installation script
└── README.md        # This file
```

## Requirements

- **Python 3.6+** (for Python tools)
- **Bash** (for shell scripts)
- **Node.js** (optional, for Node.js projects)
- **Docker** (optional, for containerization)

## Contributing

Contributions welcome! Feel free to:
- Add new project templates
- Create code generators for more languages
- Improve existing tools
- Share your vibe coding workflows

## License

MIT License - See LICENSE file for details

## Philosophy

> "The best code is the code that ships. The best tool is the one that gets out of your way."

Vibe coding is about:
- ✨ **Speed**: Get started in seconds
- 🎯 **Focus**: Minimal boilerplate, maximum productivity
- 🔄 **Iteration**: Build, test, deploy quickly
- 🤝 **Simplicity**: Tools that just work

---

**Happy Vibe Coding!** 🎉

Made with ❤️ for developers who ship
