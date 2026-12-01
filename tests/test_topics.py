"""Forum topics in the report group are made by the bot itself."""

import asyncio
from types import SimpleNamespace as NS

import bot
import pytest

KEYS = [k for k, _ in bot.REPORT_TOPICS]


class Group:
    def __init__(self, forum=True, fail_at=None, reachable=True):
        self.forum, self.fail_at, self.reachable = forum, fail_at, reachable
        self.made, self.sent, self.missing = [], [], set()

    async def get_chat(self, target):
        if not self.reachable:
            raise RuntimeError("Chat not found")
        return NS(id=target, is_forum=self.forum)

    async def create_forum_topic(self, target, name):
        if self.fail_at is not None and len(self.made) >= self.fail_at:
            raise RuntimeError("not enough rights to create a topic")
        self.made.append(name)
        return NS(message_thread_id=100 + len(self.made))

    async def send_message(self, target, text, message_thread_id=None, **kw):
        if message_thread_id in self.missing:
            raise RuntimeError("Message thread not found")
        self.sent.append(message_thread_id)


@pytest.fixture(autouse=True)
def group(world):
    bot.db.set_setting("group_id", "-1001")
    bot.forget_topics()


def make(g):
    return asyncio.run(bot.setup_topics(g))


def test_makes_all_once():
    g = Group()
    assert make(g).startswith("✅")
    assert len(g.made) == len(KEYS) == 7
    assert [bot.group_thread(k) for k in KEYS] == list(range(101, 108))
    make(g)
    assert len(g.made) == 7


def test_plain_group_and_unreachable_group_stay_general():
    for g in (Group(forum=False), Group(reachable=False)):
        make(g)
        assert g.made == [] and all(bot.group_thread(k) is None for k in KEYS)


def test_missing_permission_then_continues():
    g = Group(fail_at=2)
    assert make(g).startswith("⚠️")
    assert bot.group_thread(KEYS[1]) == 102 and bot.group_thread(KEYS[2]) is None
    g.fail_at = None
    make(g)
    assert len(g.made) == 7


def test_deleted_topic_reports_in_general_and_is_made_again():
    g = Group()
    make(g)
    g.missing = {101}
    asyncio.run(bot._send_group(g, "x", "sales"))
    assert g.sent == [None] and bot.group_thread("sales") is None
    make(g)
    assert len(g.made) == 8 and bot.group_thread("sales") == 108


def test_becoming_admin_makes_them():
    g = Group()

    def change(chat_id, can):
        return NS(my_chat_member=NS(chat=NS(id=chat_id, username=None), new_chat_member=NS(can_manage_topics=can)))
    for upd in (change(-1002, True), change(-1001, False)):
        asyncio.run(bot.on_my_chat_member(upd, NS(bot=g)))
        assert g.made == []
    asyncio.run(bot.on_my_chat_member(change(-1001, True), NS(bot=g)))
    assert len(g.made) == 7


def test_saving_a_new_group_makes_topics_there(world):
    g, out = Group(), []

    async def reply(text, **kw):
        out.append(text)
    for k in KEYS:
        bot.db.set_setting(f"topic_{k}", "9")  # the old group's numbers
    uid = bot.ADMIN_ID
    bot.db.ensure_user(uid, "a", "a")
    upd = NS(effective_user=NS(id=uid), message=NS(text="-1005", reply_text=reply), effective_message=NS(text="-1005", reply_text=reply))
    assert asyncio.run(bot.handle_state(upd, NS(bot=g, job_queue=None), "set_value", {"key": "group_id"}))
    assert bot.db.setting("group_id") == "-1005" and bot.group_thread("sales") == 101
    assert len(out) == 2 and out[1].startswith("✅")
    assert asyncio.run(bot.handle_state(upd, NS(bot=g, job_queue=None), "set_value", {"key": "group_id"}))
    assert len(g.made) == 7, "saving the same group again makes nothing"
