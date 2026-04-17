from ..common.wager import Wager
import importlib

import random

class D20(Wager):
    def __init__(self, account):
        super().__init__(__name__, account)
        self.pretty_name = "D20"

    def make_wager(self) -> bool | None:
        """Returns true if player wins, false if they lose, None if they didn't wager"""
        dc = random.randrange(7, 14)

        try:
            response = self.should_wager(dc)
        except Exception as e:
            print(f"{self.pretty_name} should_wager call failed: {e}")
        if not response:
            return 0

        roll = random.randrange(1,21)
        did_win = roll >= dc
        if self.should_log:
            print(f"Roll: {roll}, {'WIN' if did_win else 'LOSE'}")
        return self.reward if did_win else self.cost
