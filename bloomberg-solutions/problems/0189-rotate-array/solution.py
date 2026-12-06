class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # reverse first part, reverse second part, reverse whole array
      
        l = len(nums)
        k = k % l
        firstpart = l - k
        i,j = 0,firstpart - 1

        # reverse first part
        while(i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)

        i, j = firstpart, l - 1
        # reverse second part
        while (i <= j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)
        
        i,j = 0, l -1
        # reverse whole array
        while (i <= j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)
