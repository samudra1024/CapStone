import importlib
import src.app.logger as lg
def test_logging_writes(tmp_path, monkeypatch):
    monkeypatch.setenv('LOG_DIR', str(tmp_path))
    importlib.reload(lg)
    lg.logger.info('test message')
    assert (tmp_path / 'app.log').exists()
