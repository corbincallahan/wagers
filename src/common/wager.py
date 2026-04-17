import asyncio
import importlib

class Wager:
    def __init__(self, name, account):
        self.name = name.split(".")[-1]
        self.pretty_name = "PRETTY NAME NOT SET"
        self.unlock_cost = 0
        self.default_rate = 1
        self.cooldown = .1
        self.cost = -1
        self.reward = 1
        self.account = account

        self.should_log = False

        self.decider_module = importlib.import_module(f".deciders.{self.name}", "src")
        self.should_wager = self.decider_module.should_wager
        
        self.task = None

    def reload_decider(self):
        importlib.reload(self.decider_module)
        self.should_wager = self.decider_module.should_wager

    async def wait(self):
        await asyncio.sleep(self.cooldown)

    async def run(self):
        while True:
            await self.wait()
            result = self.make_wager()
            self.account.balance += result

    def start(self):
        self.task = asyncio.create_task(self.run())

    def cancel(self):
        self.task.cancel()
