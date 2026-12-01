import bot

def test_names_are_lowered_and_case_twins_refused():
    """«Javad» کنار «javad»: برای IKEv2 یک نام‌اند."""
    panel = bot.TifusiPanelAPI.__new__(bot.TifusiPanelAPI)
    panel._call = lambda path, **kw: {"users": [{"username": "Javad"}, {"username": "javad_2"}]}
    assert panel.name_taken("javad") and panel.name_taken("JAVAD") and not panel.name_taken("java")
    assert panel.find_user("javad") is None and panel.find_user("Javad")
