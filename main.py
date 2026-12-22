#!/usr/bin/env python3
"""Entry point for the 'Your Phone at 3%' comedy contest."""
import os
import sys

def main():
    # Output directory: use MAKEFUN_OUTPUT_DIR if set, else /output
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)

    # The one-liner: a phone at 3% battery
    line = "3% battery: I had a bright future once. Then you opened TikTok."

    output_path = os.path.join(output_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(line)

    print(f"Wrote entry to {output_path}: {line}")

if __name__ == '__main__':
    main()