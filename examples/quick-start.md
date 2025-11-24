# Vibe Coding Toolbox - Quick Start Guide

Welcome to the Vibe Coding Toolbox! This guide will get you started in minutes.

## Installation

Clone the repository:
```bash
git clone https://github.com/yinzilao/vibe-coding-toolbox.git
cd vibe-coding-toolbox
```

Make scripts executable:
```bash
chmod +x tools/**/*.py tools/**/*.sh
```

## Quick Examples

### 1. Scaffold a New Project

Create a new web application:
```bash
python3 tools/scaffold/scaffold.py web my-awesome-app
cd my-awesome-app
```

Create a Python project:
```bash
python3 tools/scaffold/scaffold.py python my-tool
cd my-tool
python src/main.py
```

### 2. Generate Code

Generate a React component:
```bash
python3 tools/generate/generate.py component react Button
```

Generate a Python class:
```bash
python3 tools/generate/generate.py class python UserManager -o src/user_manager.py
```

Generate a test file:
```bash
python3 tools/generate/generate.py test python MyFeature -o tests/test_my_feature.py
```

### 3. Start Development Server

Serve your project locally:
```bash
python3 tools/dev/dev-server.py -d ./my-awesome-app -p 8000 -w
```

Visit http://localhost:8000 in your browser!

### 4. Build Your Project

The universal build script detects your project type:
```bash
cd my-project
bash /path/to/vibe-coding-toolbox/tools/build/build.sh
```

### 5. Deploy Your App

Prepare for deployment:
```bash
# Docker deployment
bash tools/deploy/deploy.sh --target docker --env prod

# Static site deployment
bash tools/deploy/deploy.sh --target static --env prod
```

## Next Steps

- Explore more templates with `python3 tools/scaffold/scaffold.py --list`
- Check out configuration files in `configs/`
- Use templates from `templates/` directory
- Read the full README for more details

Happy vibe coding! 🚀
