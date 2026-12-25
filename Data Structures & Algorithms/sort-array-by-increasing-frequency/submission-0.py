
# hash table: dict[freq: [num in decreasing order] ]


class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        count = Counter(nums)

        nums.sort(key= lambda n: (count[n], -n))
        return nums


