import tempfile
import os
import pytest
from src.app.model import ModelService

@pytest.fixture(scope='function')
def temp_model_dir(monkeypatch, tmp_path):
    d = tmp_path / 'models'
    d.mkdir()
    monkeypatch.setenv('MODEL_DIR', str(d))
    return str(d)

@pytest.fixture()
def model_service(temp_model_dir):
    svc = ModelService()
    import numpy as np
    X = np.random.RandomState(42).rand(10,2)
    y = np.arange(10)
    svc.train_and_save(X,y)
    return svc

