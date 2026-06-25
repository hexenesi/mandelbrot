import numpy as np
from PIL import Image
import argparse
import sys
from multiprocessing import Pool, cpu_count
from typing import Tuple, Union

# --- Global Constants and Parameters ---

X_START, X_END = -2.0, 1.0 # Viewport X range
Y_START, Y_END = -1.5, 1.5 # Viewport Y range

RAMP = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzuvwxyz0123456789!@#$%^&*" 

MAX_ITER = 200 # Maximum iterations allowed
DEFAULT_COLOR_INTERIOR = [20, 20, 30] # Dark color for interior


def mandelbrot(c: np.ndarray, max_iter: int) -> np.ndarray:
    """Calculates the iteration count for a given complex number c using vectorization."""
    z = np.zeros_like(c, dtype=np.complex128)
    n = np.full(c.shape, max_iter, dtype=int)
    mask = np.ones(c.shape, dtype=bool)

    for i in range(max_iter):
        # Only calculate for points that haven't escaped yet
        z[mask] = z[mask] * z[mask] + c[mask]
        
        # Find which of the active points have now escaped
        escaped = mask & (np.abs(z) > 2.0)
        n[escaped] = i
        mask[escaped] = False
        
        if not np.any(mask):
            break # Stop if all points have escaped

    return n


def process_chunk(task: Tuple[np.ndarray, int, int]) -> Tuple[Union[np.ndarray, None], int]:
    """Worker function executed by each parallel process (MUST BE GLOBAL)."""
    c_segment, max_iter, start_col = task 
    try:
        # Calculate the mandelbrot set for this specific slice of columns
        iterations_slice = mandelbrot(c_segment, max_iter)
        # Crucially, we return both the result and the original starting column index.
        return iterations_slice, start_col
    except Exception as e:
        print(f"Error processing chunk starting at column {start_col}: {e}", file=sys.stderr)
        return None, start_col


def calculate_mandelbrot_grid(width: int, height: int) -> np.ndarray:
    """Calculates the escape time using parallelized NumPy operations."""
    print("--- 🌐 Starting Mandelbrot Calculation (Parallelized) ---")
    
    x = np.linspace(X_START, X_END, width)
    y = np.linspace(Y_START, Y_END, height)
    
    # Broadcasting creates the complex grid C (Height, Width)
    C = x[None, :] + y[:, None] * 1j

    # Parallel processing setup: Divide the width into chunks based on available CPU cores
    num_processes = cpu_count()
    chunk_size = max(1, width // num_processes) # Ensure at least chunk_size of 1
    
    print(f"⚙️ Using {num_processes} processes to calculate data in chunks of size ~{chunk_size}.")

    # Create a list of tasks: each task computes a slice of the grid columns
    tasks = []
    for start_col in range(0, width, chunk_size):
        end_col = min(start_col + chunk_size, width)
        # The task tuple contains (data segment, MAX_ITER, start_col) - This structure MUST be passed.
        tasks.append((C[:, start_col:end_col], MAX_ITER, start_col))

    print("Starting parallel computation...")
    with Pool(processes=num_processes) as pool:
        # results now contains a list of tuples: [(slice1, col1), (slice2, col2), ...]
        results = pool.map(process_chunk, tasks)
    
    print("✅ Calculation of escape times complete.")

    # Reassemble the results into a single H x W grid
    iterations_grid = np.empty((height, width), dtype=np.int32)
    for results_tuple in results:
        iterations_slice, start_col = results_tuple
        if iterations_slice is None:
            raise RuntimeError(f"Parallel computation failed for chunk starting at column {start_col}.")
        end_col = start_col + iterations_slice.shape[1]
        # Place the calculated slice back into the correct column position of the final grid
        iterations_grid[:, start_col:end_col] = iterations_slice

    return iterations_grid


def map_to_color_and_char(iteration_grid: np.ndarray, is_test: bool = False) -> Tuple[np.ndarray, np.ndarray]:
    """Maps the iteration count (escape time) to an RGB color and a ramp character using vectorization."""
    H, W = iteration_grid.shape
    print("--- ✨ Mapping data to colors and ASCII characters (Vectorized)...")

    # 1. Color Mapping
    interior_mask = (iteration_grid == MAX_ITER)
    exterior_mask = ~interior_mask

    rgb_image = np.zeros((H, W, 3), dtype=np.uint8)
    rgb_image[interior_mask] = DEFAULT_COLOR_INTERIOR

    # Calculate colors for exterior points
    n = iteration_grid[exterior_mask]
    norm_n = n / MAX_ITER
    r = (9 * (1 - norm_n) * np.cos(0.2 * n)).astype(np.int32) % 256
    g = (12 * np.sin(0.2 * n)).astype(np.int32) % 256
    b = (7.5 * (1 + np.cos(n / 20.0))).astype(np.int32) % 256

    rgb_image[exterior_mask] = np.stack([r, g, b], axis=-1)

    # 2. ASCII Character Mapping
    ramp_array = np.array(list(RAMP), dtype='<U1')
    char_indices = iteration_grid % len(RAMP)
    char_grid = ramp_array[char_indices]
    
    # Correctly set interior points to spaces
    char_grid[interior_mask] = ' '

    if not is_test:
        # --- Production Output Logic (Prints and Saves Files) ---
        print(f"\n🎨 Attempting to save PNG image...")
        try:
            img = Image.fromarray(rgb_image, 'RGB')
            filename = f"mandelbrot_palette_{W}x{H}.png"
            img.save(filename)
            print (f"SUCCESS: {filename} created.")
        except Exception as e:
            print(f"WARNING: Could not save PNG image (likely due to environment constraints): {e}")

        # 2. Save ASCII Text Preview
        text_output = "\n".join(["".join(char_grid[i]) for i in range(H)])
        try:
            with open("mandelbrot_text_preview.txt", "w") as f:
                f.write(text_output)
            print("SUCCESS: mandelbrot_text_preview.txt created.")
        except Exception as e:
            print(f"WARNING: Could not save text preview file (environment constraint): {e}")

    # Return both data structures regardless of test mode, for convenience in the main block/testing
    return rgb_image, char_grid


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generates Mandelbrot set visualizations with configurable size and parallel processing.")
    parser.add_argument("--width", type=int, default=800, help="Width of the output image in pixels.") 
    parser.add_argument("--height", type=int, default=400, help="Height of the output image in pixels.")

    args = parser.parse_args()
    
    # We wrap the entire execution block in a standard __main__ check for cross-process safety.
    try:
        # 1. Calculate the raw data grid (NOW PARALLEL)
        iterations = calculate_mandelbrot_grid(args.width, args.height)
        
        # 2. Map data to visible outputs and save (passing False for is_test means production run)
        map_to_color_and_char(iterations, is_test=False)
    except Exception as e:
         print(f"\n!!! CRITICAL EXECUTION ERROR: {e}")
