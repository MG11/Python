from collections import defaultdict

class Solution:
    def invalidTransactions(self, transactions: list[str]) -> list[str]:
        groups = defaultdict(list)
        invalid = set()
        for index, transaction in enumerate(transactions):
            name, time, amount, city = transaction.split(",")
            time, amount = int(time), int(amount)
            if amount > 1000:
                invalid.add(index)
            groups[name].append((time, city, index))
        for group in groups.values():
            group.sort()
            for i, (time, city, index) in enumerate(group):
                for other_time, other_city, other_index in group[i + 1:]:
                    if other_time - time > 60:
                        break
                    if city != other_city:
                        invalid.update((index, other_index))
        return [value for index, value in enumerate(transactions) if index in invalid]
