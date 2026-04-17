import asyncio
import importlib
import json
import os

from .common import wager
from .wagers import *

class Account:
    balance = 0

async def main():
    with open("data/savefile.json") as fh:
        save_data = json.load(fh)

    wagers = []

    account = Account()
    account.balance = save_data["balance"]

    wagers.append(d20.D20(account))
    wagers[0].start()
    
    try:
        while True:
            await asyncio.sleep(1)
            print(account.balance)
    except asyncio.CancelledError:
        print("Saving")

    for wager in wagers:
        wager.cancel()
    save_data["balance"] = account.balance
    with open("data/savefile.json", "w") as fh:
        json.dump(save_data, fh)
