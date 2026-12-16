class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        res = 0
        for i in range(len(nums)):
            curr, streak =nums[i], 1
            if curr -1 not in s:
                while curr + 1 in s:
                    streak+=1
                    curr+=1
                
            res = max(res, streak)
        return res

        