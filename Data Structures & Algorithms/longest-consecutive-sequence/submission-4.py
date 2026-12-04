class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums = sorted(nums)
        track = [nums[0]]
        longest = [nums[0]]
        for i in range(1, len(nums)):
            if nums[i-1] == nums[i]:
                continue
            if nums[i-1] != nums[i] - 1:
                if len(track) > len(longest):
                    longest = track
                track = []
            track.append(nums[i])
        if len(track) > len(longest):
            longest = track
            track = []
        return len(longest)