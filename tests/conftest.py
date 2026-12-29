import pytest


class StartupPredictor:
    """Stands in for the real model while the app starts."""


@pytest.fixture(autouse=True)
def no_real_model(monkeypatch):
    monkeypatch.setattr("app.main.TicketPredictor", StartupPredictor)
