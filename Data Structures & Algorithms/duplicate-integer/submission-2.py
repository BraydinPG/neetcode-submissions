class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}
        
        if len(nums) <= 1:
                return False

        for num in nums:
            if num not in count:
                count[num] = num
            else:
                return True
        return False

            
            
