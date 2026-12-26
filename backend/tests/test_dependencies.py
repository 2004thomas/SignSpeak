import pytest

from app.api import dependencies


class FakeSession:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True


def test_get_db_yields_session_and_closes(monkeypatch):
    fake_session = FakeSession()

    monkeypatch.setattr(
        dependencies,
        "SessionLocal",
        lambda: fake_session,
    )

    db_generator = dependencies.get_db()
    db = next(db_generator)

    assert db is fake_session
    assert fake_session.closed is False

    with pytest.raises(StopIteration):
        next(db_generator)

    assert fake_session.closed is True


def test_get_db_closes_session_after_exception(monkeypatch):
    fake_session = FakeSession()

    monkeypatch.setattr(
        dependencies,
        "SessionLocal",
        lambda: fake_session,
    )

    db_generator = dependencies.get_db()
    next(db_generator)

    with pytest.raises(RuntimeError, match="Test failure"):
        db_generator.throw(RuntimeError("Test failure"))

    assert fake_session.closed is True
