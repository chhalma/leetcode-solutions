"""Week 5 — Daily Practice"""

"""
Day 1 — LeetCode #238 Product of Array Except Self

Given an integer array nums, return an array where each element is the
product of all elements except itself. Must be O(n) time, no division.

nums=[1,2,3,4] → [24,12,8,6]
nums=[-1,1,0,-3,3] → [0,0,9,0,0]

3 versions to solve:
  v1. Brute Force  — O(n2) time  O(n) space  [two passes, store arrays]
  v2. Prefix + suffix arrays  — O(n) time  O(n) space  [two passes, store arrays]
  v3. Prefix + suffix O(1)    — O(n) time  O(1) space  [use output array, running suffix]
"""
def product_except_self_v1(nums: list[int]) -> list[int]:
    result = []

    def product(l1):
        pro = 1
        for n in l1:
            pro *=n
        return pro
    
    for i in range(len(nums)):
        l1 = nums[:i]+nums[i+1:]
        result.append(product(l1))
    return result

def product_except_self_v2(nums: list[int]) -> list[int]:
    n = len(nums)
    prefix = [1]*n
    suffix = [1]*n

    for i in range(1,n):
        prefix[i] = prefix[i-1]*nums[i-1]
    
    for i in range(n-2, -1 , -1):
        suffix[i] = suffix[i+1]*nums[i+1]
    
    return [prefix[i]*suffix[i] for i in range(n)]

def product_except_self_v3(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [1]*n
    for i in range(1,n):
        result[i] = result[i-1]*nums[i-1]

    suffix = 1
    for i in range(n-1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]  

    return result

"""
Day 2 — LeetCode #33 Search in Rotated Sorted Array

A sorted array was rotated at some pivot. Search for a target value.
Return its index or -1 if not found.

nums=[4,5,6,7,0,1,2], target=0 → 4
nums=[4,5,6,7,0,1,2], target=3 → -1
nums=[1], target=0              → -1

2 versions to solve:
  v1. Binary search  — O(log n) time  O(1) space  [determine which half is sorted]
  v2. Linear scan    — O(n) time      O(1) space  [brute force]
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def search_v1(nums: list[int], target: int) -> int:
    n = len(nums)
    left = 0
    right = n-1
    while left<=right:
        mid = (left+right)//2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            if nums[left] <= target <= nums[mid] :
                right = mid-1
            else:
                left = mid+1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1

def search_v2(nums: list[int], target: int) -> int:
    for i,n in enumerate(nums):
        if target == n:
            return i
    return -1


"""
Day 3 — LeetCode #98 Validate Binary Search Tree

Given a binary tree, determine if it is a valid BST.
A valid BST: left subtree < node < right subtree (all nodes, not just direct children).

    2
   / \
  1   3   → True

    5
   / \
  1   4
     / \
    3   6  → False (4 is in right subtree of 5 but 4 < 5)

2 versions to solve:
  v1. DFS with min/max bounds  — O(n) time  O(h) space  [pass valid range down]
  v2. Inorder traversal        — O(n) time  O(n) space  [inorder of BST must be sorted]
"""
def is_valid_bst_v1(root: TreeNode) -> bool:
    def dfs(node, min_val, max_val):
        if not node:
            return True
        if node.val <= min_val or node.val >= max_val:
            return False
        return dfs(node.left, min_val, node.val) and dfs(node.right, node.val, max_val)
    
    return dfs(root, float('-inf'), float('inf'))

def is_valid_bst_v2(root: TreeNode) -> bool:
    stack = []
    prev =  float('-inf')
    node = root

    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if node.val <= prev:
            return False
        prev = node.val
        node = node.right
    return True
"""
Day 4 — LeetCode #39 Combination Sum

Given an array of distinct integers and a target, return all combinations
that sum to target. Same number can be used unlimited times.

candidates=[2,3,6,7], target=7 → [[2,2,3],[7]]
candidates=[2,3],     target=6 → [[2,2,2],[2,4] wait: [2,2,2],[3,3]]

2 versions to solve:
  v1. Backtracking         — O(n^(t/m)) time  O(t/m) space  [pick and recurse, allow reuse]
  v2. Backtracking + sort  — O(n^(t/m)) time  O(t/m) space  [prune early with sorted input]
"""
def combination_sum_v1(candidates: list[int], target: int) -> list[list[int]]:
    result = []

    def backtrtacking (start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return 
        if remaining < 0:
            return
        for i in range(start, len(candidates)):
            current.append(candidates[i])
            backtrtacking(i, current, remaining-candidates[i])
            current.pop()
    backtrtacking(0,[],target)
    return result
    
def combination_sum_v2(candidates: list[int], target: int) -> list[list[int]]:
    candidates = sorted(candidates)
    result = []
    def backtacking(start, current, remaining):
        if remaining == 0:
            result.append(current[:])
            return
        if remaining < 0:
            return

        for i in range(start, len (candidates)):
            if candidates[i] > remaining:
                break
            current.append(candidates[i])
            backtacking(i, current, remaining - candidates[i])
            current.pop()

    backtacking(0,[],target)
    return result


"""
Day 5 — LeetCode #300 Longest Increasing Subsequence

Given an integer array, return the length of the longest strictly
increasing subsequence.

nums=[10,9,2,5,3,7,101,18] → 4  ([2,3,7,101])
nums=[0,1,0,3,2,3]         → 4  ([0,1,2,3])
nums=[7,7,7,7]             → 1

2 versions to solve:
  v1. DP array        — O(n²) time   O(n) space  [dp[i] = longest ending at i]
  v2. Binary search   — O(n log n)   O(n) space  [patience sorting / tails array]
"""
def length_of_lis_v1(nums: list[int]) -> int:
    dp = [1]*len(nums)
    
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j]<nums[i]:
                dp[i] =  max(dp[i],dp[j]+1)
    return max(dp)

from bisect import bisect_left
def length_of_lis_v2(nums: list[int]) -> int:
    tails = []
    for n in nums:
        i = bisect_left(tails,n)
        if i == len(tails):
            tails.append(n)
        else:
            tails[i] = n
    return len(tails)
