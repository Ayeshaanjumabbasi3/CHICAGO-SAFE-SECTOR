"""Numerical contracts for probability calibration and map exports."""
import numpy as np
import pandas as pd
from src.planning_tools import temperatures, map_export


def test_temperature_identity_and_normalization():
    p=np.array([[.2,.3,.5],[.01,.98,.01]])
    np.testing.assert_allclose(temperatures(p,1),p)
    scaled=temperatures(p,2)
    np.testing.assert_allclose(scaled.sum(axis=1),1)
    assert (scaled.max(axis=1)<p.max(axis=1)).all()


def test_map_export_is_valid_png():
    frame=pd.DataFrame({'color':['#ee7388']},index=['8826641903fffff'])
    image,png=map_export(frame,'FORECAST target 2026-11-02','Change comparison','Change')
    assert image.size==(1400,1400)
    assert png.startswith(b'\x89PNG\r\n\x1a\n')
