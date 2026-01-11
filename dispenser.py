class Dispenser:
    def __init__(self):
        self.pool = 0

    def deposit(self, amount):
        self.pool += amount

    def distribute(self, holders):
        total_supply = sum(holders.values())
        allocations = {}

        for wallet, balance in holders.items():
            share = balance / total_supply if total_supply > 0 else 0
            allocations[wallet] = share * self.pool

        self.pool = 0
        return allocations