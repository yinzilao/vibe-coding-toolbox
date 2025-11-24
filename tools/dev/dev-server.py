#!/usr/bin/env python3
"""
Vibe Coding Toolbox - Development Server

Simple development server with live reload capabilities.
"""

import sys
import os
import argparse
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import threading
import time


class VibeHTTPRequestHandler(SimpleHTTPRequestHandler):
    """Custom HTTP request handler with better defaults."""
    
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Log with custom format."""
        sys.stdout.write(f"[{self.log_date_time_string()}] {format%args}\n")


def watch_directory(directory, interval=1):
    """Watch directory for changes (simple implementation)."""
    mtimes = {}
    
    def get_mtimes(path):
        times = {}
        for item in Path(path).rglob('*'):
            if item.is_file():
                times[str(item)] = item.stat().st_mtime
        return times
    
    mtimes = get_mtimes(directory)
    
    while True:
        time.sleep(interval)
        new_mtimes = get_mtimes(directory)
        
        changed = [f for f in new_mtimes if new_mtimes.get(f) != mtimes.get(f)]
        if changed:
            print(f"\n[CHANGED] {len(changed)} file(s) modified")
            # Show first 5 changed files
            for i, f in enumerate(changed):
                if i >= 5:
                    break
                print(f"  - {Path(f).name}")
            mtimes = new_mtimes


def start_server(directory, port, watch):
    """Start the development server."""
    os.chdir(directory)
    
    if watch:
        watcher = threading.Thread(
            target=watch_directory, 
            args=(directory,),
            daemon=True
        )
        watcher.start()
        print(f"👀 Watching for changes in {directory}")
    
    server = HTTPServer(('localhost', port), VibeHTTPRequestHandler)
    
    print(f"\n🚀 Vibe Dev Server running!")
    print(f"   URL: http://localhost:{port}")
    print(f"   Directory: {directory}")
    print(f"\n   Press Ctrl+C to stop\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped")
        return 0


def main():
    parser = argparse.ArgumentParser(
        description='Vibe Coding Toolbox - Development Server'
    )
    
    parser.add_argument('-d', '--directory', default='.', help='Directory to serve')
    parser.add_argument('-p', '--port', type=int, default=8000, help='Port to use')
    parser.add_argument('-w', '--watch', action='store_true', help='Watch for file changes')
    
    args = parser.parse_args()
    
    directory = Path(args.directory).absolute()
    
    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist")
        return 1
    
    return start_server(directory, args.port, args.watch)


if __name__ == '__main__':
    sys.exit(main())
