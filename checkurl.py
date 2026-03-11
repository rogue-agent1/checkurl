#!/usr/bin/env python3
"""checkurl - Check if URLs are reachable. Zero deps."""
import sys,urllib.request
def main():
    for url in sys.argv[1:] or sys.stdin:
        url=url.strip()
        try:
            r=urllib.request.urlopen(url,timeout=5)
            print(f'✓ {r.status} {url}')
        except Exception as e:
            print(f'✗ {url}: {e}')
if __name__=='__main__':main()
