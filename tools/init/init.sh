#!/bin/bash
# Vibe Coding Toolbox - Initialize Existing Project

set -e

echo "🎯 Vibe Init - Add tooling to existing project"
echo ""

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
TOOLBOX_DIR="$( cd "$SCRIPT_DIR/../.." && pwd )"

show_help() {
    cat << EOF
Usage: init.sh [OPTIONS]

Initialize an existing project with Vibe tooling

Options:
    --gitignore    Add .gitignore
    --docker       Add Dockerfile and docker-compose
    --configs      Add ESLint, Prettier, TypeScript configs
    --all          Add all of the above
    --help         Show this help

Examples:
    init.sh --all
    init.sh --gitignore --docker
EOF
}

GITIGNORE=false
DOCKER=false
CONFIGS=false

if [ $# -eq 0 ]; then
    show_help
    exit 0
fi

while [[ $# -gt 0 ]]; do
    case $1 in
        --gitignore)
            GITIGNORE=true
            shift
            ;;
        --docker)
            DOCKER=true
            shift
            ;;
        --configs)
            CONFIGS=true
            shift
            ;;
        --all)
            GITIGNORE=true
            DOCKER=true
            CONFIGS=true
            shift
            ;;
        --help)
            show_help
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            show_help
            exit 1
            ;;
    esac
done

echo "Initializing project in: $(pwd)"
echo ""

if [ "$GITIGNORE" = true ]; then
    if [ -f ".gitignore" ]; then
        echo "⚠ .gitignore already exists (skipping)"
    else
        echo "Adding .gitignore..."
        cp "$TOOLBOX_DIR/templates/gitignore.template" .gitignore
        echo "✓ Created .gitignore"
    fi
fi

if [ "$DOCKER" = true ]; then
    if [ -f "Dockerfile" ]; then
        echo "⚠ Dockerfile already exists (skipping)"
    else
        echo "Adding Dockerfile..."
        cp "$TOOLBOX_DIR/templates/dockerfile.template" Dockerfile
        echo "✓ Created Dockerfile"
    fi
    
    if [ -f "docker-compose.yml" ]; then
        echo "⚠ docker-compose.yml already exists (skipping)"
    else
        echo "Adding docker-compose.yml..."
        cp "$TOOLBOX_DIR/templates/docker-compose.template" docker-compose.yml
        echo "✓ Created docker-compose.yml"
    fi
fi

if [ "$CONFIGS" = true ]; then
    echo "Adding configuration files..."
    
    if [ ! -f ".eslintrc.json" ]; then
        cp "$TOOLBOX_DIR/configs/eslint.json" .eslintrc.json
        echo "✓ Created .eslintrc.json"
    else
        echo "⚠ .eslintrc.json already exists (skipping)"
    fi
    
    if [ ! -f ".prettierrc" ]; then
        cp "$TOOLBOX_DIR/configs/prettier.json" .prettierrc
        echo "✓ Created .prettierrc"
    else
        echo "⚠ .prettierrc already exists (skipping)"
    fi
    
    if [ ! -f "tsconfig.json" ]; then
        cp "$TOOLBOX_DIR/configs/tsconfig.json" tsconfig.json
        echo "✓ Created tsconfig.json"
    else
        echo "⚠ tsconfig.json already exists (skipping)"
    fi
fi

echo ""
echo "✅ Project initialized!"
echo ""
echo "Next steps:"
echo "  - Review and customize the added files"
echo "  - Use 'vibe generate' to add components"
echo "  - Use 'vibe dev' to start development"
echo "  - Use 'vibe build' to build your project"
echo ""
