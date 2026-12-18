class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for k in range(len(nums)-2):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            i = k+1
            j = len(nums) -1
            while i < j:
                s3 = nums[i] + nums[j] + nums[k]
                if s3 < 0:
                    i +=1 
                elif s3 > 0:
                    j-=1
                else:
                    res.append([nums[i],nums[j],nums[k]])  
                    i+=1
                    j-=1
                    while nums[i] == nums[i-1] and i<j:
                        i+=1
        return res

        