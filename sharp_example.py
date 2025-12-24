#!/usr/bin/env python3
"""
Example script for using Apple's SHARP Gaussian splat library.

This script demonstrates how to convert 2D images to 3D Gaussian splats using SHARP.
"""

import argparse
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(
        description='Convert 2D images to 3D Gaussian splats using SHARP'
    )
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='Path to input image or directory of images'
    )
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Path to output directory for .ply files'
    )
    parser.add_argument(
        '-c', '--checkpoint',
        help='Path to model checkpoint (optional, will auto-download if not specified)'
    )
    parser.add_argument(
        '--render',
        action='store_true',
        help='Also generate rendered video (requires CUDA GPU)'
    )

    args = parser.parse_args()

    # Validate input
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input path '{args.input}' does not exist", file=sys.stderr)
        return 1

    # Create output directory
    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)

    # Build sharp command
    cmd_parts = ['sharp', 'predict', '-i', args.input, '-o', args.output]

    if args.checkpoint:
        cmd_parts.extend(['-c', args.checkpoint])

    if args.render:
        cmd_parts.append('--render')

    cmd = ' '.join(cmd_parts)

    print("Running SHARP with the following command:")
    print(f"  {cmd}")
    print()

    # Note: In production, you would actually execute this
    # For now, we just show what would be run
    print("To execute this:")
    print(f"  1. Ensure SHARP is installed: pip install -r requirements.txt")
    print(f"  2. Run: {cmd}")
    print()
    print("Expected output:")
    print(f"  - .ply files in {args.output}/")
    if args.render:
        print(f"  - Rendered videos in {args.output}/")

    return 0

if __name__ == '__main__':
    sys.exit(main())
