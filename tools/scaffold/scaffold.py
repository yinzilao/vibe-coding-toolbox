#!/usr/bin/env python3
"""
Vibe Coding Toolbox - Project Scaffolding Tool

Quickly scaffold new projects with common structures and boilerplates.
"""

import os
import sys
import argparse
from pathlib import Path


TEMPLATES = {
    'web': {
        'name': 'Web Application',
        'structure': {
            'src': {
                'index.html': '<!DOCTYPE html>\n<html>\n<head>\n    <title>Vibe App</title>\n    <link rel="stylesheet" href="styles.css">\n</head>\n<body>\n    <h1>Hello Vibe!</h1>\n    <script src="app.js"></script>\n</body>\n</html>',
                'styles.css': 'body {\n    font-family: system-ui, -apple-system, sans-serif;\n    max-width: 800px;\n    margin: 0 auto;\n    padding: 2rem;\n}\n',
                'app.js': 'console.log("Vibe app ready!");\n',
            },
            'README.md': '# My Vibe Web App\n\nBuilt with the Vibe Coding Toolbox.\n',
        }
    },
    'python': {
        'name': 'Python Project',
        'structure': {
            'src': {
                '__init__.py': '',
                'main.py': '#!/usr/bin/env python3\n"""Main application entry point."""\n\ndef main():\n    print("Hello from Vibe!")\n\nif __name__ == "__main__":\n    main()\n',
            },
            'tests': {
                '__init__.py': '',
                'test_main.py': 'import unittest\n\nclass TestMain(unittest.TestCase):\n    def test_placeholder(self):\n        self.assertTrue(True)\n',
            },
            'requirements.txt': '# Add your dependencies here\n',
            'README.md': '# My Vibe Python Project\n\nBuilt with the Vibe Coding Toolbox.\n',
        }
    },
    'node': {
        'name': 'Node.js Project',
        'structure': {
            'src': {
                'index.js': 'console.log("Hello from Vibe!");\n',
            },
            'package.json': '{\n  "name": "vibe-app",\n  "version": "1.0.0",\n  "description": "A Vibe coding project",\n  "main": "src/index.js",\n  "scripts": {\n    "start": "node src/index.js"\n  }\n}\n',
            'README.md': '# My Vibe Node Project\n\nBuilt with the Vibe Coding Toolbox.\n',
        }
    },
    'api': {
        'name': 'REST API',
        'structure': {
            'src': {
                'server.py': '#!/usr/bin/env python3\n"""Simple REST API server."""\nfrom http.server import HTTPServer, BaseHTTPRequestHandler\nimport json\n\nclass APIHandler(BaseHTTPRequestHandler):\n    def do_GET(self):\n        self.send_response(200)\n        self.send_header("Content-type", "application/json")\n        self.end_headers()\n        self.wfile.write(json.dumps({"status": "ok", "message": "Vibe API"}).encode())\n\nif __name__ == "__main__":\n    server = HTTPServer(("localhost", 8000), APIHandler)\n    print("API running on http://localhost:8000")\n    server.serve_forever()\n',
            },
            'README.md': '# My Vibe API\n\nBuilt with the Vibe Coding Toolbox.\n\n## Usage\n\n```bash\npython src/server.py\n```\n',
        }
    }
}


def create_structure(base_path, structure):
    """Recursively create directory structure with files."""
    for name, content in structure.items():
        path = base_path / name
        if isinstance(content, dict):
            path.mkdir(parents=True, exist_ok=True)
            create_structure(path, content)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            print(f"  Created: {path.relative_to(base_path.parent)}")


def scaffold_project(project_type, project_name, output_dir='.'):
    """Scaffold a new project."""
    if project_type not in TEMPLATES:
        print(f"Error: Unknown project type '{project_type}'")
        print(f"Available types: {', '.join(TEMPLATES.keys())}")
        return 1
    
    template = TEMPLATES[project_type]
    project_path = Path(output_dir) / project_name
    
    if project_path.exists():
        print(f"Error: Directory '{project_path}' already exists")
        return 1
    
    print(f"Creating {template['name']}: {project_name}")
    project_path.mkdir(parents=True)
    
    create_structure(project_path, template['structure'])
    
    print(f"\n✓ Project '{project_name}' created successfully!")
    print(f"  Location: {project_path.absolute()}")
    print(f"\nNext steps:")
    print(f"  cd {project_name}")
    
    if project_type == 'python':
        print(f"  python src/main.py")
    elif project_type == 'node':
        print(f"  npm install")
        print(f"  npm start")
    elif project_type == 'api':
        print(f"  python src/server.py")
    elif project_type == 'web':
        print(f"  Open src/index.html in your browser")
    
    return 0


def main():
    parser = argparse.ArgumentParser(
        description='Vibe Coding Toolbox - Project Scaffolding',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Available project types:
  web     - Web application with HTML/CSS/JS
  python  - Python project with tests
  node    - Node.js application
  api     - REST API server

Examples:
  %(prog)s web my-website
  %(prog)s python my-tool
  %(prog)s api my-service
        '''
    )
    
    parser.add_argument('type', nargs='?', help='Project type')
    parser.add_argument('name', nargs='?', help='Project name')
    parser.add_argument('-o', '--output', default='.', help='Output directory')
    parser.add_argument('--list', action='store_true', help='List available templates')
    
    args = parser.parse_args()
    
    if args.list:
        print("Available project templates:")
        for key, template in TEMPLATES.items():
            print(f"  {key:10} - {template['name']}")
        return 0
    
    if not args.type or not args.name:
        parser.error("type and name are required unless using --list")
    
    return scaffold_project(args.type, args.name, args.output)


if __name__ == '__main__':
    sys.exit(main())
