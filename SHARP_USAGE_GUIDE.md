# SHARP - Apple's Gaussian Splat Library

## Overview

SHARP (Sharp Monocular View Synthesis) is Apple's experimental AI model that converts 2D images into 3D Gaussian splats in under a second. Released in December 2025, it represents a significant advancement in view synthesis technology.

## Key Features

- Converts single 2D photographs into 3D Gaussian representations
- Processes images in less than a second on standard GPUs
- Generates high-resolution photorealistic renders for nearby views
- Metric representation with absolute scale
- State-of-the-art performance: reduces LPIPS by 25-34% and DISTS by 21-43% vs. best prior models
- 3 orders of magnitude faster synthesis time than previous approaches

## Installation

### Requirements

- Python 3.13 (recommended)
- CUDA GPU (for video rendering; prediction works on CPU, CUDA, and MPS)
- Several GB of disk space for CUDA libraries

### Setup

```bash
# Create conda environment
conda create -n sharp python=3.13
conda activate sharp

# Clone the repository
git clone https://github.com/apple/ml-sharp.git
cd ml-sharp

# Install dependencies
pip install -r requirements.txt

# Verify installation
sharp --help
```

## Usage

### Basic Prediction

Convert 2D images to 3D Gaussian splats (.ply files):

```bash
sharp predict -i /path/to/input/images -o /path/to/output/gaussians
```

The model checkpoint will be downloaded automatically on first run to `~/.cache/torch/hub/checkpoints/`.

### Using Manual Checkpoint

```bash
# Download model
wget https://ml-site.cdn-apple.com/models/sharp/sharp_2572gikvuh.pt

# Run with specific checkpoint
sharp predict -i /path/to/input/images -o /path/to/output/gaussians -c sharp_2572gikvuh.pt
```

### Rendering Trajectories (CUDA GPU only)

Generate videos with camera trajectories:

```bash
# Predict and render in one step
sharp predict -i /path/to/input/images -o /path/to/output/gaussians --render

# Or render from existing gaussians
sharp render -i /path/to/output/gaussians -o /path/to/output/renderings
```

## Output Format

SHARP generates 3D Gaussian Splat files in PLY format:
- Compatible with various public 3DGS renderers
- Uses OpenCV coordinate convention (x right, y down, z forward)
- Scene center positioned roughly at (0, 0, +z)
- When using 3rd party renderers, scale and rotate to re-center the scene accordingly

## Coordinate System

- **X-axis**: Right
- **Y-axis**: Down
- **Z-axis**: Forward
- **Origin**: Scene center at approximately (0, 0, +z)

## Performance

- **Speed**: < 1 second per image on standard GPU
- **Quality**: State-of-the-art photorealistic rendering
- **Real-time**: Rendered output at high resolution in real-time

## Technical Details

The model regresses 3D Gaussian parameters directly from a single image via a feedforward neural network pass. The resulting Gaussian representation can be rendered in real time using standard 3DGS renderers like gsplat.

## Citation

```bibtex
@inproceedings{Sharp2025:arxiv,
  title      = {Sharp Monocular View Synthesis in Less Than a Second},
  author     = {Lars Mescheder and Wei Dong and Shiwei Li and Xuyang Bai and Marcel Santos and Peiyun Hu and Bruno Lecouat and Mingmin Zhen and Ama\"{e}l Delaunoy and Tian Fang and Yanghai Tsin and Stephan R. Richter and Vladlen Koltun},
  journal    = {arXiv preprint arXiv:2512.10685},
  year       = {2025},
  url        = {https://arxiv.org/abs/2512.10685},
}
```

## Resources

- **Project Page**: https://apple.github.io/ml-sharp/
- **GitHub**: https://github.com/apple/ml-sharp
- **Paper**: https://arxiv.org/abs/2512.10685
- **Model Weights**: https://ml-site.cdn-apple.com/models/sharp/

## Example Workflow

1. Prepare input images (JPEG, PNG, etc.)
2. Run SHARP prediction to generate PLY files
3. Load PLY files in a 3DGS renderer (e.g., MetalSplatter for Apple devices)
4. Explore the 3D scene with novel view synthesis

## Compatible Renderers

- gsplat (included in dependencies)
- MetalSplatter (for iOS/macOS/visionOS)
- Various other public 3DGS renderers

## License

Check the repository for license information:
- Code: See [LICENSE](https://github.com/apple/ml-sharp/blob/main/LICENSE)
- Model: See [LICENSE_MODEL](https://github.com/apple/ml-sharp/blob/main/LICENSE_MODEL)
