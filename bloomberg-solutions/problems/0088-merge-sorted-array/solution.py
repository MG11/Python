class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m-1
        j = n-1
        k = m+n-1
        while(k >= 0 and i >= 0 and j >= 0):
            if nums1[i] <= nums2[j]:
                nums1[k] = nums2[j]
                j = j-1
            elif nums2[j] < nums1[i]:
                nums1[k] = nums1[i]
                i = i-1
            k = k-1
            print(nums1)
        
        if(i == -1):
            while(k >=0 and j >= 0):
                nums1[k] = nums2[j]
                k = k-1
                j = j-1
        print(nums1)
