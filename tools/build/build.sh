#!/bin/bash
# Vibe Coding Toolbox - Universal Build Script

set -e

echo "🔨 Vibe Build Tool"
echo ""

# Detect project type
detect_project_type() {
    if [ -f "package.json" ]; then
        echo "node"
    elif [ -f "setup.py" ] || [ -f "pyproject.toml" ]; then
        echo "python"
    elif [ -f "pom.xml" ]; then
        echo "maven"
    elif [ -f "Cargo.toml" ]; then
        echo "rust"
    elif [ -f "go.mod" ]; then
        echo "go"
    else
        echo "unknown"
    fi
}

PROJECT_TYPE=$(detect_project_type)

echo "📦 Detected project type: $PROJECT_TYPE"
echo ""

case $PROJECT_TYPE in
    node)
        echo "Installing dependencies..."
        npm install
        echo ""
        if grep -q '"build"' package.json; then
            echo "Building project..."
            npm run build
        else
            echo "No build script found in package.json"
        fi
        ;;
    
    python)
        echo "Setting up Python environment..."
        if [ ! -d "venv" ]; then
            python3 -m venv venv
        fi
        source venv/bin/activate
        
        if [ -f "requirements.txt" ]; then
            echo "Installing dependencies..."
            pip install -r requirements.txt
        fi
        
        if [ -f "setup.py" ]; then
            echo "Installing package..."
            pip install -e .
        fi
        ;;
    
    maven)
        echo "Building with Maven..."
        mvn clean package
        ;;
    
    rust)
        echo "Building with Cargo..."
        cargo build --release
        ;;
    
    go)
        echo "Building with Go..."
        go build -o bin/ ./...
        ;;
    
    unknown)
        echo "⚠️  Could not detect project type"
        echo "Supported types: Node.js, Python, Maven, Rust, Go"
        exit 1
        ;;
esac

echo ""
echo "✅ Build complete!"
