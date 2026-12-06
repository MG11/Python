class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        setData = set()

        for num in nums:
            if num in setData:
                return True
            setData.add(num)
        return False
