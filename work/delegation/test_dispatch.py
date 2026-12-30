"""Disposable generated sessions. No private case, staff account, model or native runtime."""
import json
from secrets import token_hex
import unittest

from delegation.dispatch import Budget, Session, InvalidEvidence, LIMIT, SLOTS, START, STEP
from delegation.turns import BadReply, Window, validate, invoke_block


class Echo:
    def start(self, *_):
        pass

    def transmit(self, *_):
        return True


def job():
    return token_hex(10)


class DispatchTests(unittest.TestCase):
    def test_slot_and_action_boundaries(self):
        b = Budget(10)
        handles = [job() for _ in range(10)]
        for h in handles[:SLOTS]:
            self.assertTrue(b.acquire(h))
        self.assertFalse(b.acquire(handles[SLOTS]))
        for h in handles[SLOTS:]:
            b.release(next(iter(b.live)))
            self.assertTrue(b.acquire(h))
        self.assertEqual(len(b.live), SLOTS)
        for _ in range(10 * LIMIT):
            b.take()
        with self.assertRaises(InvalidEvidence):
            b.take()

    def test_independent_mailboxes_and_resume(self):
        texts = [job(), job(), job()]
        refs = [job(), job(), job()]
        handles = [job(), job()]
        messages = [dict(tick=i, ref=r, text=texts[i]) for i, r in enumerate(refs)]
        case = dict(handles=handles, capacity={"code": 2}, messages=messages)
        note = job()
        visible = {}

        def policy(view):
            i = (view["now"]["minute"]-START)//STEP
            actor = view["handle"]
            visible[actor, i] = view
            if actor == "manager":
                if i < 2:
                    return dict(op="start", ref=refs[i], role="code")
                if i == 2:
                    return dict(op="park", job=handles[0], note=note)
                if i == 3:
                    return dict(op="relay", job=handles[0], ref=refs[2])
                if i == 4:
                    return dict(op="resume", job=handles[0])
            elif i == 1:
                return dict(op="say", message=actor)
            return dict(op="wait")
        Session(case, Echo(), policy, job()).execute()
        self.assertNotIn((handles[0], 2), visible)
        self.assertNotIn((handles[0], 3), visible)
        after = visible[handles[0], 4]
        self.assertEqual(after["history"], [])
        self.assertEqual([e["text"] for e in after["now"]["events"]], [note, texts[2]])
        self.assertNotIn(texts[0], json.dumps(after))
        self.assertNotIn(texts[1], json.dumps(after))
        self.assertNotIn(texts[2], json.dumps(visible[handles[1], 35]))
        self.assertFalse(any(e["type"] == "worker" for e in visible["manager", 1]["now"]["events"]))
        self.assertEqual(sum(e["type"] == "worker" for e in visible["manager", 2]["now"]["events"]), 2)

    def test_ten_open_jobs_five_slots(self):
        handles = [job() for _ in range(10)]
        refs = [job() for _ in handles]
        case = dict(handles=handles, capacity={"code": len(handles)},
                    messages=[dict(tick=i, ref=r, text=job()) for i, r in enumerate(refs)])
        manager = []

        def policy(view):
            if view["handle"] == "manager":
                i = len(manager)
                manager.append(view["now"])
                if i <= 5:
                    return dict(op="start", ref=refs[i], role="code")
                if 6 <= i <= 15:
                    j = (i-6)//2
                    if not i % 2:
                        return dict(op="park", job=handles[j], note=job())
                    return dict(op="start", ref=refs[5+j], role="code")
            return {"op": "wait"}

        world = Session(case, Echo(), policy, job())
        world.execute()
        self.assertEqual(len(world.jobs), 10)
        self.assertEqual(len(world.budget.live), SLOTS)
        self.assertEqual(manager[6]["feedback"], {"error": "slots full"})
        self.assertTrue(all(v["slots_left"] >= 0 for v in manager))

    def test_input_mutation_cannot_rewrite_history(self):
        w = Window("code", job())
        obs = dict(minute=START, feedback={}, events=[])
        def policy(v):
            v["now"]["minute"] = -1
            v["history"].clear()
            return {"op": "list"}
        w.offline(obs, policy)
        self.assertEqual(w.exchanges[0]["observation"]["minute"], START)
        self.assertEqual(obs["minute"], START)

    def test_invalid_tool_use(self):
        from delegation.workbench import Workbench
        from unittest.mock import Mock
        bench = Workbench({"project": {}}, Mock())
        for rejected in ({"error":"timeout"}, {"actual":[]}, {"actual":[{"bad":True}]}):
            bench.link.call.return_value = rejected
            with self.assertRaises(InvalidEvidence):
                bench.program({},[[]])
        w = Window("code", job())
        obs = {"minute": START}
        b = invoke_block({"op": "list"}, job())
        for blocks in [[], [b, b], [dict(b, type="text")], [dict(b, name="place")],
                       [dict(b, input={"op": "write"})], [dict(b, input={"extra": True})],
                       [dict(b, id="")], [dict(b, input=None)]]:
            with self.assertRaises(BadReply):
                w.accept(obs, dict(stop_reason="tool_use", content=blocks))
        for end in ("refusal", "max_tokens", "end_turn", None):
            with self.assertRaises(BadReply):
                w.accept(obs, dict(stop_reason=end, content=[b]))
        self.assertEqual(w.exchanges, [])
        w.accept(obs, dict(stop_reason="tool_use", content=[b]))
        with self.assertRaises(BadReply):
            w.accept(obs, dict(stop_reason="tool_use", content=[b]))
        for role, action in [("manager", {"op": "place"}), ("code", {"op": "read", "file": "../x"}),
                             ("browser", {"op": "draft", "quantity": True}),
                             ("desktop", {"op": "keys", "cells": [{"ref": "A3", "text": "=9"}]})]:
            with self.assertRaises(BadReply):
                validate(role, action)

    def test_leading_text_preserved(self):
        w = Window("manager", job())
        reply = dict(stop_reason="tool_use",content=[{"type":"text","text":"Checking."},
                                                   invoke_block({"op":"wait"}, job())])
        w.accept({"minute":START},reply)
        p = w.payload({"minute": START+STEP}, "sonnet", "claude-sonnet-offline")
        self.assertEqual(p["messages"][1]["content"],reply["content"])

    def test_request_round_trip(self):
        for role in ("manager", "code", "desktop", "browser"):
            w = Window(role, job())
            w.offline({"minute": START}, lambda _: {"op": "wait"})
            payloads = []
            for family in ("haiku", "sonnet"):
                p = w.payload({"minute": START + STEP}, family, f"claude-{family}-offline")
                self.assertEqual(p["tool_choice"], {"type": "auto", "disable_parallel_tool_use": True})
                payloads.append(p)
                u, a, r = p["messages"]
                self.assertEqual(a["content"][0]["id"], r["content"][0]["tool_use_id"])
                self.assertEqual(r["content"][0]["type"], "tool_result")
                self.assertEqual(json.loads(json.dumps(p)), p)
                p.pop("model")
            self.assertEqual(*payloads)
            with self.assertRaises(ValueError):
                w.payload({}, "other", "bad")


if __name__ == "__main__":
    unittest.main()
