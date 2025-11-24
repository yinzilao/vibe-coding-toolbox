#!/bin/bash
# Vibe Coding Toolbox - Deployment Helper

set -e

echo "🚀 Vibe Deploy Tool"
echo ""

show_help() {
    cat << EOF
Usage: deploy.sh [OPTIONS]

Options:
    --target TARGET     Deployment target (docker, static, heroku)
    --env ENV          Environment (dev, staging, prod)
    --help             Show this help message

Examples:
    deploy.sh --target docker
    deploy.sh --target static --env prod
EOF
}

TARGET=""
ENV="prod"

while [[ $# -gt 0 ]]; do
    case $1 in
        --target)
            TARGET="$2"
            shift 2
            ;;
        --env)
            ENV="$2"
            shift 2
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

if [ -z "$TARGET" ]; then
    echo "Error: --target is required"
    show_help
    exit 1
fi

echo "Target: $TARGET"
echo "Environment: $ENV"
echo ""

case $TARGET in
    docker)
        echo "🐳 Deploying with Docker..."
        
        if [ ! -f "Dockerfile" ]; then
            echo "Creating Dockerfile..."
            cat > Dockerfile << 'DOCKERFILE'
FROM node:16-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
DOCKERFILE
        fi
        
        docker build -t vibe-app:$ENV .
        echo "✅ Docker image built: vibe-app:$ENV"
        ;;
    
    static)
        echo "📦 Preparing static deployment..."
        
        if [ -d "dist" ]; then
            DEPLOY_DIR="dist"
        elif [ -d "build" ]; then
            DEPLOY_DIR="build"
        else
            echo "Error: No dist or build directory found"
            exit 1
        fi
        
        echo "Deploy directory: $DEPLOY_DIR"
        echo ""
        echo "Upload $DEPLOY_DIR to your static hosting provider:"
        echo "  - Netlify: netlify deploy --prod --dir=$DEPLOY_DIR"
        echo "  - Vercel: vercel --prod"
        echo "  - GitHub Pages: git subtree push --prefix $DEPLOY_DIR origin gh-pages"
        ;;
    
    heroku)
        echo "☁️  Deploying to Heroku..."
        
        if ! command -v heroku &> /dev/null; then
            echo "Error: Heroku CLI not found"
            echo "Install: https://devcenter.heroku.com/articles/heroku-cli"
            exit 1
        fi
        
        # Try to create app, but don't fail if it already exists
        if ! heroku apps:info &> /dev/null; then
            heroku create --stack heroku-22
        else
            echo "Using existing Heroku app"
        fi
        
        git push heroku main:main || git push heroku master:main
        echo "✅ Deployed to Heroku"
        ;;
    
    *)
        echo "Error: Unknown target '$TARGET'"
        echo "Supported targets: docker, static, heroku"
        exit 1
        ;;
esac

echo ""
echo "✅ Deployment preparation complete!"
