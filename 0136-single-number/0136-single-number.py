class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hashlist = {}
        for n in nums:
            if n not in hashlist:
                hashlist[n] = 1
            else:
                hashlist[n] += 1
        for m in hashlist:
            if hashlist[m] == 1:
                return m