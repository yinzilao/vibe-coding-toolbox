#!/usr/bin/env python3
"""
Vibe Coding Toolbox - Code Generator

Generate common code patterns and boilerplate.
"""

import sys
import argparse
from datetime import datetime


GENERATORS = {
    'component': {
        'react': lambda name: f'''import React from 'react';

export const {name} = () => {{
  return (
    <div className="{str(name).lower()}">
      <h2>{name}</h2>
    </div>
  );
}};
''',
        'vue': lambda name: f'''<template>
  <div class="{str(name).lower()}">
    <h2>{name}</h2>
  </div>
</template>

<script>
export default {{
  name: '{name}'
}}
</script>

<style scoped>
.{str(name).lower()} {{
  /* Add styles here */
}}
</style>
'''
    },
    'class': {
        'python': lambda name: f'''class {name}:
    """A {name} class."""
    
    def __init__(self):
        """Initialize {name}."""
        pass
    
    def __str__(self):
        return f"{name}()"
''',
        'javascript': lambda name: f'''class {name} {{
  constructor() {{
    // Initialize {name}
  }}
  
  toString() {{
    return '{name}';
  }}
}}

export default {name};
''',
        'java': lambda name: f'''public class {name} {{
    
    public {name}() {{
        // Initialize {name}
    }}
    
    @Override
    public String toString() {{
        return "{name}";
    }}
}}
'''
    },
    'model': {
        'python': lambda name: f'''from dataclasses import dataclass
from datetime import datetime

@dataclass
class {name}:
    """A {name} model."""
    id: int = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
''',
        'typescript': lambda name: f'''export interface {name} {{
  id?: number;
  createdAt?: Date;
}}

export class {name}Model implements {name} {{
  id?: number;
  createdAt?: Date;
  
  constructor(data?: Partial<{name}>) {{
    Object.assign(this, data);
    if (!this.createdAt) {{
      this.createdAt = new Date();
    }}
  }}
}}
'''
    },
    'test': {
        'python': lambda name: f'''import unittest

class Test{name}(unittest.TestCase):
    """Test cases for {name}."""
    
    def setUp(self):
        """Set up test fixtures."""
        pass
    
    def test_placeholder(self):
        """Test placeholder."""
        self.assertTrue(True)
    
    def tearDown(self):
        """Clean up after tests."""
        pass

if __name__ == '__main__':
    unittest.main()
''',
        'javascript': lambda name: f'''describe('{name}', () => {{
  beforeEach(() => {{
    // Set up
  }});
  
  it('should work', () => {{
    expect(true).toBe(true);
  }});
  
  afterEach(() => {{
    // Clean up
  }});
}});
'''
    },
    'crud': {
        'python': lambda name: f'''class {name}Repository:
    """Repository for {name} CRUD operations."""
    
    def __init__(self):
        self.items = {{}}
        self.next_id = 1
    
    def create(self, item):
        """Create a new {str(name).lower()}."""
        item['id'] = self.next_id
        self.items[self.next_id] = item
        self.next_id += 1
        return item
    
    def read(self, id):
        """Read a {str(name).lower()} by ID."""
        return self.items.get(id)
    
    def update(self, id, item):
        """Update a {str(name).lower()}."""
        if id in self.items:
            self.items[id].update(item)
            return self.items[id]
        return None
    
    def delete(self, id):
        """Delete a {str(name).lower()}."""
        return self.items.pop(id, None)
    
    def list(self):
        """List all {str(name).lower()}s."""
        return list(self.items.values())
'''
    }
}


def generate_code(code_type, language, name):
    """Generate code based on type, language, and name."""
    if code_type not in GENERATORS:
        print(f"Error: Unknown code type '{code_type}'")
        print(f"Available types: {', '.join(GENERATORS.keys())}")
        return None
    
    templates = GENERATORS[code_type]
    
    if language not in templates:
        print(f"Error: Language '{language}' not available for type '{code_type}'")
        print(f"Available languages: {', '.join(templates.keys())}")
        return None
    
    return templates[language](name)


def main():
    parser = argparse.ArgumentParser(
        description='Vibe Coding Toolbox - Code Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s class python MyClass
  %(prog)s component react Button
  %(prog)s test python MyFeature
  %(prog)s model typescript User
  %(prog)s crud python Product
        '''
    )
    
    parser.add_argument('type', help='Code type to generate')
    parser.add_argument('language', help='Programming language')
    parser.add_argument('name', help='Name of the generated code')
    parser.add_argument('-o', '--output', help='Output file (default: stdout)')
    
    args = parser.parse_args()
    
    code = generate_code(args.type, args.language, args.name)
    
    if code is None:
        return 1
    
    if args.output:
        with open(args.output, 'w') as f:
            f.write(code)
        print(f"✓ Generated {args.type} code written to {args.output}")
    else:
        print(code)
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
