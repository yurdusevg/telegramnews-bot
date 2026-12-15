from database import Database


def test_alarm_crud(tmp_path):
    db = Database(str(tmp_path / "test.db"))

    db.set_alarm(123, "teknoloji", 30)
    assert db.get_alarms(123) == [(123, "teknoloji", 30)]

    db.set_alarm(123, "teknoloji", 60)
    assert db.get_alarms(123) == [(123, "teknoloji", 60)]

    db.remove_alarm(123, "teknoloji")
    assert db.get_alarms(123) == []


def test_alarms_are_isolated_by_chat(tmp_path):
    db = Database(str(tmp_path / "test.db"))

    db.set_alarm(100, "spor", 15)
    db.set_alarm(200, "ekonomi", 20)

    assert db.get_alarms(100) == [(100, "spor", 15)]
    assert db.get_alarms(200) == [(200, "ekonomi", 20)]
