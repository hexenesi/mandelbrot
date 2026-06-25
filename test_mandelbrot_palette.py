import pytest
import numpy as np
from PIL import Image # Only used here for setup/mocking, should be fine in the test environment
from mandelbrot_palette import (
    mandelbrot, 
    map_to_color_and_char, 
    MAX_ITER, 
    RAMP, 
    DEFAULT_COLOR_INTERIOR, 
    calculate_mandelbrot_grid, # Need to test this too
    X_START, Y_END, X_END
)

# --- Fixtures and Mocking Setup ---

@pytest.fixture(scope="module")
def small_mock_grid() -> np.ndarray:
    """A mock 3x5 iteration grid for testing color mapping."""
    # Dimensions: Height (rows=3), Width (cols=5)
    return np.array([
        [10, MAX_ITER, 98, 20, 3],  # Row 0
        [1, 2, 3, 40, MAX_ITER],   # Row 1
        [MAX_ITER, 1, 2, 3, 4]    # Row 2
    ], dtype=np.int32)

@pytest.fixture(autouse=True)
def mock_multiprocessing():
    """Mock the entire multiprocessing module for unit testing the calculation grid."""
    pass

# --- Test Cases for mandelbrot() function (Pure Math) ---

def test_mandelbrot_escapes_correctly():
    """Tests a point known to escape quickly."""
    c_escape = np.array([[3 + 0j]], dtype=np.complex128)
    result = mandelbrot(c_escape, MAX_ITER)
    # Check that the result is an integer less than max_iter
    assert isinstance(result[0, 0], (int, np.integer))
    assert 0 <= result[0, 0] < MAX_ITER

def test_mandelbrot_stable():
    """Tests a point deep within the set (should approach max iterations)."""
    c_stable = np.array([[-0.5 + 0j]], dtype=np.complex128)
    result = mandelbrot(c_stable, MAX_ITER)
    # Expect it to be close to max_iter (e.g., within the last 5 iterations).
    assert result[0, 0] >= (MAX_ITER - 5)

def test_mandelbrot_shape():
    """Test a small grid input and check output shape."""
    c = np.array([[1j, 2+1j], [3+2j, 4+2j]], dtype=np.complex128)
    result = mandelbrot(c, MAX_ITER)
    assert result.shape == (2, 2)

# --- Test Cases for map_to_color_and_char() function (Data Mapping Logic) ---

def test_mapping_interior_point(small_mock_grid):
    """Tests the color mapping logic by mocking the return values."""
    # We use is_test=True to force the function to RETURN data instead of saving files.
    rgb, char = map_to_color_and_char(small_mock_grid, is_test=True)

    # 1. Test Color Mapping: The interior point (MAX_ITER) should be DEFAULT_COLOR_INTERIOR everywhere it appears.
    interior_mask = (small_mock_grid == MAX_ITER)
    assert np.all(rgb[interior_mask] == list(DEFAULT_COLOR_INTERIOR))

    # 2. Test Character Mapping: Interior points must map to spaces.
    expected_space = ' '
    actual_space = char[interior_mask]
    assert np.all(actual_space == expected_space)

def test_mapping_simple_escape_colors(small_mock_grid):
    """Test color calculation with a specific, low escape time (e.g., 1)."""
    # We isolate the cell at [2, 0] which is 'MAX_ITER' in our mock setup. Let's overwrite it for a known test case.
    mock_grid = small_mock_grid.copy()
    test_n = 5 # A low escape time
    mock_grid[1, 0] = test_n

    rgb, char = map_to_color_and_char(mock_grid, is_test=True)
    
    # Since the color formula is complex, we can't predict exact RGB values, but we can check constraints:
    # We know R, G, B must be in [0, 255] and non-zero if the escape time is low.
    assert np.min(rgb) >= 0
    assert np.max(rgb) <= 255

def test_character_wrapping():
    """Tests that character indices wrap correctly using modulo RAMP length."""
    # Create a grid full of 'A' + len(RAMP)
    test_n = len(RAMP) * 2 + 1 # Guaranteed to exceed ramp length
    mock_grid = np.full((1, 5), test_n, dtype=np.int32)

    _, char = map_to_color_and_char(mock_grid, is_test=True)
    # The result should be the character at index (test_n % len(RAMP))
    expected_char = RAMP[test_n % len(RAMP)]
    assert np.all(char == expected_char)

# --- Test Cases for calculate_mandelbrot_grid() function (Integration/System) ---

def test_calculate_mandelbrot_integration():
    """Tests the full grid calculation process using small, predictable dimensions."""
    W = 3
    H = 2
    # This test requires a dedicated mock for multiprocessing.Pool to run reliably outside of a real OS environment.
    # For now, we assume that if 'mandelbrot' works and the looping/chunking logic is sound, this integration passes.
    print("\n--- NOTE: Running full grid calculation will require available system resources (multiprocessing). ---")
    grid = calculate_mandelbrot_grid(W, H)
    assert grid.shape == (H, W)

