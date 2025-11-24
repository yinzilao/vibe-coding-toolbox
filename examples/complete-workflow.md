# Complete Vibe Coding Workflow Example

This example demonstrates the complete workflow from project creation to deployment.

## Scenario: Building a Simple TODO API

### Step 1: Scaffold the Project

```bash
# Create a new API project
./vibe scaffold api todo-api
cd todo-api
```

### Step 2: Generate Code Components

```bash
# Generate a CRUD repository
./vibe generate crud python Todo -o src/repository.py

# Generate a model
./vibe generate model python TodoItem -o src/models.py

# Generate tests
./vibe generate test python TodoRepository -o tests/test_repository.py
```

### Step 3: Develop Locally

```bash
# Start the development server (in another terminal if needed)
./vibe dev -d . -p 8000 -w

# Or run the API server directly
python src/server.py
```

### Step 4: Build the Project

```bash
# The build script auto-detects Python and sets up environment
./vibe build
```

### Step 5: Deploy

```bash
# Option 1: Deploy with Docker
./vibe deploy --target docker --env prod

# Option 2: Deploy to Heroku
./vibe deploy --target heroku

# Option 3: Deploy as static site (if you have a frontend)
./vibe deploy --target static
```

## Another Example: React Component Library

### Create a Node.js project
```bash
./vibe scaffold node component-library
cd component-library
```

### Generate React components
```bash
./vibe generate component react Button -o src/Button.jsx
./vibe generate component react Card -o src/Card.jsx
./vibe generate component react Modal -o src/Modal.jsx
```

### Generate tests
```bash
./vibe generate test javascript Button -o tests/Button.test.js
./vibe generate test javascript Card -o tests/Card.test.js
```

### Development and deployment
```bash
# Develop locally
./vibe dev -d . -p 3000 -w

# Build for production
./vibe build

# Deploy
./vibe deploy --target static --env prod
```

## Tips for Maximum Productivity

1. **Use templates as starting points** - Scaffold projects quickly and customize
2. **Generate boilerplate** - Save time on repetitive code patterns
3. **Iterate fast** - Use the dev server with watch mode for instant feedback
4. **Deploy early** - Test in production-like environments often
5. **Customize freely** - All generated code is yours to modify

## Common Workflows

### Full-Stack Web App
```bash
# Backend
./vibe scaffold api backend
cd backend
./vibe generate crud python User -o src/users.py

# Frontend
cd ..
./vibe scaffold web frontend
cd frontend
./vibe generate component react UserList
```

### Python CLI Tool
```bash
./vibe scaffold python mytool
cd mytool
./vibe generate class python CommandHandler -o src/cli.py
./vibe generate test python CommandHandler -o tests/test_cli.py
```

### Microservice
```bash
./vibe scaffold api my-service
cd my-service
./vibe generate model python Service -o src/models.py
./vibe generate crud python Service -o src/repository.py
./vibe deploy --target docker
```

Happy vibe coding! 🚀
