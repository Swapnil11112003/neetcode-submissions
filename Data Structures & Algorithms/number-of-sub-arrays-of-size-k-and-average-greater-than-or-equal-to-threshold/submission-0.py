class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        res = 0
        sub_arr = []

        for r in range(len(arr)):   
            sub_arr.append(arr[r])
            
            if len(sub_arr) == k:
                avg = sum(sub_arr) / k
                if avg >= threshold:
                    res += 1
                sub_arr.remove(sub_arr[0])
                
        return res

            
        