def should_wager(dc: int) -> bool:
    """Determines whether you will accept the wager
    
    A D20 is rolled. You win if the result is greater than or equal to dc.
    """
    # return "y" in input(f"Accept D20 wager with DC: {dc}? ")
    return dc < 11