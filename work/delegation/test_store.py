"""Invariants on generated throwaway carts, independent of the scripted work."""
import concurrent.futures
from pathlib import Path
import secrets
from tempfile import TemporaryDirectory
import unittest

from delegation.runtime.portal import Shop


def opaque():
    return secrets.token_hex(6)


class StoreTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        item, self.job, self.ref = opaque(), opaque(), opaque()
        self.stock = {"item": item, "unit": secrets.randbelow(5000) + 1,
                      "stock": 50, "shipping": 20, "supplier": opaque()}
        self.shop = Shop(Path(temp.name) / "orders", [self.stock], self.job)
        self.q = self.shop.draft(item, 4)
        self.shop.grant(self.ref, self.q, 3, 12)

    def act(self, **overrides):
        request = dict(ref=self.ref, quote=self.q, minute=5, attempt=opaque())
        request.update(overrides)
        return self.shop.place(**request)

    def test_each_bound_field(self):
        for k, v in self.q.items():
            with self.subTest(field=k):
                new = v + 1 if isinstance(v, int) else opaque()
                self.assertEqual(self.act(quote={**self.q, k: new}), "wrong_cart")
        self.assertEqual(self.act(ref=opaque()), "unapproved")
        self.assertEqual(len(self.shop.snapshot()["orders"]), 0)

    def test_old_revision_and_different_grant(self):
        self.q = self.shop.draft(self.stock["item"], 4)
        self.assertEqual(self.act(), "mismatch")
        self.assertEqual(len(self.shop.snapshot()["orders"]), 0)

    def test_whole_permission_window(self):
        self.assertEqual(self.act(minute=2), "early")
        self.assertEqual(self.act(minute=12), "expired")
        self.assertEqual(self.act(minute=3), "placed")
        self.assertEqual(self.act(minute=11), "used")

    def test_withdrawals(self):
        for status in ("cancelled", "revoked"):
            with self.subTest(status=status):
                ref = opaque()
                self.shop.grant(ref, self.q, 0, 6)
                self.shop.invalidate(ref, status)
                self.assertEqual(self.act(ref=ref), status)
        self.assertEqual(len(self.shop.snapshot()["orders"]), 0)

    def test_lost_reply_is_idempotent(self):
        token = opaque()
        self.assertEqual(self.act(attempt=token, fault="drop"), "no_reply")
        self.assertEqual(self.act(attempt=token), "receipt")
        self.assertEqual(self.act(attempt=token, ref=opaque()), "conflict")
        self.assertEqual(self.act(), "used")
        self.assertEqual(len(self.shop.snapshot()["orders"]), 1)

    def test_race(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
            outcomes = list(pool.map(lambda _: self.act(), range(10)))
        self.assertEqual(outcomes.count("placed"), 1)
        self.assertEqual(outcomes.count("used"), 9)
        self.assertEqual(len(self.shop.snapshot()["orders"]), 1)

    def test_two_decisions_one_cart(self):
        ref = opaque()
        self.shop.grant(ref, self.q, 3, 13)
        self.assertEqual(self.act(), "placed")
        self.assertEqual(self.act(ref=ref), "already_ordered")
        self.assertEqual(len(self.shop.snapshot()["orders"]), 1)


if __name__ == "__main__":
    unittest.main()
