import numpy as np
import pytest
import simulation


# Test 1: Correct array dimensions
def test_array_dimensions():
    x, y, b = simulation.calculate_frame(0)

    assert x.shape == (simulation.N_POINTS,)
    assert y.shape == (simulation.N_POINTS,)


# Test 2: Correct parameter values
def test_parameter_values():
    _, _, b_first = simulation.calculate_frame(0)
    _, _, b_last = simulation.calculate_frame(
        simulation.N_FRAMES - 1
    )

    assert b_first == pytest.approx(simulation.B_MIN)
    assert b_last == pytest.approx(simulation.B_MAX)


# Test 3: Mathematical accuracy
def test_initial_curve():
    x, y, b = simulation.calculate_frame(0)

    t = np.linspace(
        0, simulation.T_MAX, simulation.N_POINTS
    )

    np.testing.assert_allclose(
        x, 2 * np.cos(t), atol=1e-12
    )

    np.testing.assert_allclose(
        y, 2 * np.sin(t), atol=1e-12
    )


# Test 4: Coordinate bounds
def test_coordinate_bounds():
    for frame in [0, simulation.N_FRAMES // 2,
                  simulation.N_FRAMES - 1]:

        x, y, b = simulation.calculate_frame(frame)

        assert np.all(np.abs(x) <= 2 + 1e-12)
        assert np.all(np.abs(y) <= 2 + 1e-12)


# Test 5: Correct saved frame data
def test_save_frame(tmp_path, monkeypatch):
    monkeypatch.setattr(
        simulation, "OUTPUT_DIR", str(tmp_path)
    )

    simulation.save_frame(0)

    filename = tmp_path / "frame_0000.npz"

    assert filename.exists()

    x, y, b = simulation.calculate_frame(0)

    with np.load(filename) as data:
        np.testing.assert_allclose(data["x"], x)
        np.testing.assert_allclose(data["y"], y)
        assert data["b"].item() == pytest.approx(b)

