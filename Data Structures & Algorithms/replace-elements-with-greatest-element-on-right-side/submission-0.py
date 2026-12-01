class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        if len(arr) == 1:
            return [-1]
        for i in range(0, len(arr) - 1):
            max = arr[i + 1]
            for j in range(i + 1, len(arr)):
                if arr[j] > max:
                    max = arr[j]
            arr[i] = max
        
        arr[len(arr) - 1] = -1
        return arr

        