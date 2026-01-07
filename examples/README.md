# SHARP Gaussian Splat Examples

This directory contains example inputs and outputs for Apple's SHARP library.

## Directory Structure

```
examples/
├── input_images/      # Sample input images
├── output_ply/        # Example PLY output files
└── README.md          # This file
```

## Example PLY Files

The `output_ply/` directory contains example Gaussian splat files in PLY format.These files demonstrate the output format from SHARP:

- **example_gaussian_splat.ply** - A minimal example showing the PLY file structure

## PLY File Format

SHARP generates 3D Gaussian Splat files with the following properties:

### Vertex Properties
- `x, y, z` - 3D position coordinates
- `nx, ny, nz` - Normal vectors
- `f_dc_0, f_dc_1, f_dc_2` - Spherical harmonic coefficients (RGB color)
- `opacity` - Transparency value
- `scale_0, scale_1, scale_2` - Gaussian scale parameters
- `rot_0, rot_1, rot_2, rot_3` - Rotation quaternion

### Coordinate System
SHARP follows OpenCV conventions:
- X-axis: Points right
- Y-axis: Points down
- Z-axis: Points forward
- Origin: Approximately at (0, 0, +z)

## Usage

To generate your own PLY files:

```bash
# Run SHARP on an input image
sharp predict -i input_images/ -o output_ply/

# The output will be .ply files compatible with various 3DGS renderers
```

## Viewing PLY Files

You can view these files using:
- **gsplat** - Python library for rendering Gaussian splats
- **MetalSplatter** - Native renderer for Apple platforms (iOS, macOS, visionOS)
- **3D viewers** - Many 3D modeling tools can open PLY files

## Notes

- Binary PLY format is used for efficiency
- Each Gaussian is represented as a vertex with associated properties
- Files can contain thousands to millions of Gaussians depending on scene complexity
- Real SHARP outputs will have binary data after the header; this example shows the header structure
