class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        new = []

        i, j = 0, 0

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                new.append(nums1[i])
                i += 1
            else:
                new.append(nums2[j])
                j += 1

        while i < len(nums1):
            new.append(nums1[i])
            i += 1

        while j < len(nums2):
            new.append(nums2[j])
            j += 1
        print(new)
        if len(new) % 2 == 1:
            mid = len(new) // 2
            return new[mid]
        else:
            mid1, mid2 = len(new) // 2 - 1, len(new) // 2
            return((new[mid1] + new[mid2]) / 2)
