# 🎨 Mandelbrot Palette Generator

A highly optimized Python tool that generates breathtaking visualizations of the Mandelbrot set. It uses multi-core parallel processing and vectorized NumPy operations to produce both a high-resolution PNG image and an ASCII text preview.

## ✨ Key Features

- **Performance:** Lightning-fast calculation using `multiprocessing.Pool` and NumPy vectorization distributed across all available CPU cores.
- **Scalable Resolution:** Control output dimensions via `--width` and `--height` command-line arguments.
- **Artistic Coloring:** A trigonometric coloring algorithm produces rich, gradient-based palettes far beyond simple color banding.
- **Dual Output:** Generates both a high-fidelity **PNG image** (`mandelbrot_palette_WxH.png`) and a portable **ASCII text preview** (`mandelbrot_text_preview.txt`).
- **Robustness:** Per-chunk error handling in parallel workers ensures a single failed chunk does not crash the entire run.

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `numpy` | Core numerical and matrix calculations |
| `Pillow` | Saving the generated visualization as a PNG image |
| `pytest` | Running the unit test suite (development only) |

> `multiprocessing` is part of the Python standard library and requires no installation.

## 🛠️ Installation

**1. Clone the repository:**

```bash
git clone <repository-url>
cd mandelbrot
```

**2. Create and activate a virtual environment (recommended):**

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
# .venv\Scripts\activate       # Windows
```

**3. Install required dependencies:**

```bash
pip install numpy Pillow pytest
```

## 🚀 Usage

Run the script from your terminal. The default resolution is `800x400`.

### Command Syntax

```bash
python mandelbrot_palette.py [--width W] [--height H]
```

**Arguments:**

| Argument | Type | Default | Description |
|---|---|---|---|
| `--width` | `int` | `800` | Output image width in pixels |
| `--height` | `int` | `400` | Output image height in pixels |

### Examples

**Default run (800×400):**

```bash
python mandelbrot_palette.py
```

**Full HD (1920×1080):**

```bash
python mandelbrot_palette.py --width 1920 --height 1080
```

**Quick preview (400×200):**

```bash
python mandelbrot_palette.py --width 400 --height 200
```

Each successful run produces:
- `mandelbrot_palette_<W>x<H>.png` — the full-color PNG image
- `mandelbrot_text_preview.txt` — the ASCII character representation

## 🧪 Testing

The project includes a unit test suite covering the Mandelbrot calculation engine, color mapping logic, and ASCII character wrapping — independent of file I/O or multiprocessing overhead.

**Run all tests:**

```bash
pytest test_mandelbrot_palette.py
```

**Expected output:**

```
collected 7 items

test_mandelbrot_palette.py .......    [100%]

7 passed in 0.10s
```
