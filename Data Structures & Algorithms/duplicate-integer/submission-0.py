class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''for i in range(len(nums)-1):
            if nums[i]!=nums[i-1]:
                return False
                break
            else:
                return True'''
        freq={}
        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
        for i in range(len(nums)):
            if freq[nums[i]]>1:
                return True
                break 
        else:
            return False