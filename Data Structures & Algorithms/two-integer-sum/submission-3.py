class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''nums.sort()
        left=0
        right=len(nums)-1
        while left<right:
            summ=nums[left]+nums[right]
            if summ==target:
                return [left,right]
                break 
            else:
                if summ<target:
                    left+=1
                else:
                    right-=1'''
        freq={}
        for i in range(len(nums)):
            complement=target-nums[i]
            if complement in freq:
                return [freq[complement],i]
            else:
                freq[nums[i]]=i