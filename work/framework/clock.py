"""Deterministic calendar and event queue. All times in simulated minutes."""
from collections import Counter
from dataclasses import dataclass, field
from heapq import heappush, heappop
from itertools import count
import random

from planning.schedule import order


def appointment(position):
    if position < 0:
        raise ValueError("Negative calendar position")
    day, slot = divmod(position, 16)
    return day * 1440 + 540 + 30 * slot


@dataclass(order=True, frozen=True)
class Event:
    due: int
    serial: int
    kind: str = field(compare=False)
    job: str = field(compare=False)
    body: dict = field(compare=False)


class Clock:
    def __init__(self, start=540):
        self.now = start
        self.pending = []
        self.serial = count()

    def put(self, when: int, kind: str, job: str, **body):
        if when < self.now:
            raise ValueError("Cannot schedule into the past")
        event = Event(when, next(self.serial), kind, job, body)
        heappush(self.pending, event)
        return event

    def wake(self):
        # Events arriving inside a turn wait until the next turn. Simultaneous
        # arrivals have a single wake and retain their declared order.
        if not self.pending:
            raise StopIteration
        due = self.pending[0].due
        self.now = max(self.now, due)
        batch = []
        while self.pending and self.pending[0].due == due:
            batch.append(heappop(self.pending))
        return batch

    def add_messages(self, jobs, seed):
        if len(jobs) not in (1, 10) or any(len(lines) != 6 for lines in jobs.values()):
            raise ValueError("This schedule needs one or ten six-message jobs")
        keys = list(jobs)
        if len(keys) == 10:
            rng = random.Random(seed)
            pairs = [keys[k:k+2] for k in range(0, 10, 2)]
            rng.shuffle(pairs)
            for pair in pairs:
                rng.shuffle(pair)
            keys = [j for pair in pairs for j in pair]
            slots = [k for _, k in order]
        else:
            slots = [0]*6
        counts = Counter()
        for pos, slot in enumerate(slots):
            key = keys[slot]
            n = counts[key]
            self.put(appointment(pos), "user", key, turn=n+1, text=jobs[key][n])
            counts[key] += 1
        return keys
