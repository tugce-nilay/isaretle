from types import SimpleNamespace

import numpy as np

from features import landmarks_to_vector


def fake_hand():
    rng = np.random.default_rng(0)
    pts = rng.random((21, 3))
    return SimpleNamespace(
        landmark=[SimpleNamespace(x=p[0], y=p[1], z=p[2]) for p in pts])


def test_vector_length():
    assert landmarks_to_vector(fake_hand()).shape == (63,)


def test_wrist_is_origin():
    assert np.allclose(landmarks_to_vector(fake_hand())[:3], 0)


def test_scaled_to_unit():
    assert np.isclose(np.abs(landmarks_to_vector(fake_hand())).max(), 1.0)
