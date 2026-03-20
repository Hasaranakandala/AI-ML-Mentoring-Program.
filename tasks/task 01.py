from typing import List

def topkfrequent(nums: List[int], k: int) -> List[int]:
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    
    sorted_nums = sorted(freq.keys(), key=lambda x: (-freq[x], x))
    
    return sorted_nums[:k]
nums = list(map(int, input("Enter numbers separting spaces : ").split()))
k = int(input("Enter k: "))

result = topkfrequent(nums, k)
print("output:", result)
