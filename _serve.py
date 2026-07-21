#!/usr/bin/env python3
"""Local preview server (not deployed). Serves the site with extensionless URLs like GitHub Pages."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import http.server

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = super().translate_path(path)
        return p

http.server.ThreadingHTTPServer(("127.0.0.1", 4173), Handler).serve_forever()
