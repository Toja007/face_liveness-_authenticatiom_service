import numpy as np

import pytest

from app.utils.similarity import cosine_similarity


def test_identical_vectors():

    a = np.array([1., 2., 3.])

    b = np.array([1., 2., 3.])

    similarity = cosine_similarity(a, b)

    assert similarity == pytest.approx(1.0, abs=1e-6)


def test_different_vectors():

    a = np.array([1., 0., 0.])

    b = np.array([0., 1., 0.])

    similarity = cosine_similarity(a, b)

    assert similarity < 0.1