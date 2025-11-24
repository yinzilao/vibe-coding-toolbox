# Contributing to Vibe Coding Toolbox

Thank you for your interest in contributing! This toolbox is all about making development faster and more enjoyable.

## How to Contribute

### Adding New Templates

1. Edit `tools/scaffold/scaffold.py`
2. Add your template to the `TEMPLATES` dictionary
3. Test it with: `python3 tools/scaffold/scaffold.py your-template test-project`

### Adding Code Generators

1. Edit `tools/generate/generate.py`
2. Add your generator to the `GENERATORS` dictionary
3. Test it with: `python3 tools/generate/generate.py type language Name`

### Improving Tools

- Tools should be simple and focused
- Minimize dependencies where possible
- Include helpful error messages
- Add examples to documentation

### Code Style

- Python: Follow PEP 8
- Shell: Use bash with `set -e`
- Keep scripts portable and well-commented

### Testing

Before submitting:
1. Test your changes manually
2. Ensure scripts are executable (`chmod +x`)
3. Verify help messages are clear
4. Update README if adding new features

## Ideas Welcome

Some ideas for contributions:
- More project templates (React, Django, FastAPI, etc.)
- Additional code generators
- CI/CD pipeline templates
- Docker improvements
- Testing utilities
- Documentation improvements

## Questions?

Open an issue to discuss your ideas or ask questions!

## Code of Conduct

Be respectful, helpful, and welcoming to all contributors.
