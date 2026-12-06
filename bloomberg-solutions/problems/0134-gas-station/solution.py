class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        
        fuel_remaining = 0
        start = 0

        for i in range(len(gas)):
            fuel_remaining += gas[i] - cost[i]
            if(fuel_remaining < 0):
                start = i + 1
                fuel_remaining = 0
        return start
