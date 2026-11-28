class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        merges = nums1[:m] + nums2[:n]
        merges.sort()

        nums1[:] = merges