# 🎨 Mandelbrot Palette Generator

A highly optimized Python tool designed to generate breathtaking visualizations of the Mandelbrot set. This application calculates fractal patterns using multi-core processing and outputs both high-resolution PNG images and a readable ASCII text preview.

## ✨ Key Features

- **Performance:** Achieves lightning-fast calculation speeds by leveraging and NumPy vectorization across multiple CPU cores.
- **Scalable Resolution:** Easily control the output size using command-line arguments ( and ).
- **Artistic Coloring:** Implements a sophisticated coloring algorithm that creates natural, gradient-rich palettes, moving significantly beyond simple color banding.
- **Dual Output:** Saves both a high-fidelity **PNG file** (for visual use) and a portable **ASCII text preview** (for sharing/diffing).

## 📦 Dependencies

This project relies on standard scientific Python libraries:

- : For all core numerical and matrix calculations.
- : Required for saving the final PNG image files.
- ============================= test session starts ==============================
  platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0
  rootdir: /home/jpcazarez/python/mandelbrot
  plugins: anyio-4.12.1, mock-3.15.1, typeguard-4.4.4
  collected 7 items

test_mandelbrot_palette.py ....... [100%]

============================== 7 passed in 0.10s ===============================: Used solely by developers to run the internal test suite.

### Setup Instructions

1.  **Clone Repository:**
    _(Initial setup)_: Use and navigate into the resulting directory.

2.  **Virtual Environment (Recommended):**
    It is best practice to isolate project dependencies using a virtual environment.

3.  **Install Libraries:**
    Install the required packages using pip:
    Requirement already satisfied: numpy in /home/jpcazarez/.pyenv/versions/games/lib/python3.13/site-packages (1.26.4)
    Requirement already satisfied: Pillow in /home/jpcazarez/.pyenv/versions/games/lib/python3.13/site-packages (11.2.1)

## 🚀 Usage Guide (Running the Visualization)

Run the script from your terminal using Python, providing width and height arguments. The default resolution is set to 800x400 for quick previews.

### Command Syntax

**Arguments:**

- : Integer specifying the output image width in pixels (Default: ).
- : Integer specifying the output image height in pixels (Default: ).

### Examples

**1. Standard Run (Using Defaults):**

\*(This will generate and

# 🎨 Mandelbrot Palette Generator

The Mandelbrot Palette Generator is a specialized Python tool designed to calculate and visualize the complex fractal set known as the Mandelbrot Set. This project outputs the visualization in two primary
formats: a high-resolution PNG image file and an optional ASCII text preview for console display.

## 🚀 Features

- **High Resolution Output:** Generates detailed images up to specified dimensions (e.g., 1920x1080).
- **Performance Optimized:** Utilizes Python's `multiprocessing` module to distribute the intensive calculation load across multiple CPU cores, significantly reducing computation time for large resolutions.
- **Dual Output Support:** Can output both a visually rich PNG file and an interpretable ASCII representation of the fractal pattern in the console.
- **Robustness:** The computational engine includes error handling to ensure that failures in single calculation chunks do not crash the entire program.

## ⚙ Dependencies

This project relies on standard scientific computing libraries:

- `numpy`: For efficient array and mathematical operations fundamental to complex number handling.
- `Pillow (PIL)`: For image processing, specifically saving the generated data grid as a PNG file.
- `multiprocessing`: Python's built-in module used for parallelizing computation across CPU cores.

### Installation

To set up the environment, run the following commands in your terminal within the project root directory:

```bash
# Note: It is recommended to use a virtual environment (venv)
python -m venv .venv
source .venv/bin/activate

# Install required dependencies
pip install numpy Pillow pytest

## 💻 Usage Instructions

The primary entry point for generating the visualization is running mandelbrot_palette.py.

### Basic Execution

To run with default parameters (e.g., standard resolution and maximum iterations):

python mandelbrot_palette.py

### Customizing Size (Recommended)

You can specify the desired output width (--width) and height (--height) to tailor the visualization to specific screen or print dimensions:

python mandelbrot_palette.py --width 1920 --height 1080

### Advanced Options

- Maximum Iterations: Increase calculation depth by using --max_iter <N>. Warning: Increasing iterations significantly increases computation time.

  python mandelbrot_palette.py --width 1920 --height 1080 --max_iter 500

- Output File: The script automatically handles saving the image output (e.g., mandelbrot_palette_[WIDTH]x[HEIGHT].png) in the current directory.

## 🧪 Testing and Quality Assurance

The project includes a comprehensive unit test suite located in test_mandelbrot_palette.py. This suite ensures mathematical accuracy of the Mandelbrot calculation and validates the proper assembly of the color
mapping logic, independent of file I/O or multiprocessing overhead.

To run all tests:

pytest

If you wish to check a specific file:

pytest test_mandelbrot_palette.py

```
