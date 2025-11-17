def test_model_train_and_predict(model_service):
    p = model_service.predict(country='IND')
    assert isinstance(p, float)

def test_baseline_exists(model_service):
    model_service.load_models()
    assert model_service._baseline is not None
