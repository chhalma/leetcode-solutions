"""Week 7 — Daily Practice"""

"""
Day 1 — LeetCode #124 Binary Tree Maximum Path Sum

A path in a binary tree is a sequence of nodes where each pair of adjacent
nodes has an edge. A node can only appear once. The path does not need to
pass through the root. Return the maximum path sum.

    1
   / \
  2   3   → 6  (2+1+3)

  -10
  /  \
 9   20
    /  \
   15   7  → 42  (15+20+7)

2 versions to solve:
  v1. DFS with nonlocal  — O(n) time  O(h) space  [track max as global]
  v2. DFS return tuple   — O(n) time  O(h) space  [return (gain, max_path)]
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum_v1(root: TreeNode) -> int:
    sum = float('-inf')

    def dfs(node):
        nonlocal sum

        if not node:
            return 0
        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)
        sum = max(sum, left +node.val+right)

        return node.val + max(left, right)

    dfs(root)
    return sum
def max_path_sum_v2(root: TreeNode) -> int:
    def dfs(node):
        if not node:
            return (0, float('-inf'))

        left_gain, left_max = dfs(node.left)
        right_gain, right_max = dfs(node.right)

        left_gain = max(left_gain, 0)
        right_gain = max(right_gain,0)

        gain = node.val +max(left_gain, right_gain)
        max_path =  max(left_gain+node.val+right_gain,left_max,right_max)
        return (gain, max_path)

    return dfs(root)[1]


"""
Day 2 — LeetCode #297 Serialize and Deserialize Binary Tree

Design an algorithm to serialize a binary tree to a string and
deserialize that string back to the tree.

    1
   / \
  2   3
     / \
    4   5

serialize → "1,2,N,N,3,4,N,N,5,N,N"
deserialize → original tree

2 versions to solve:
  v1. DFS (preorder)  — O(n) time  O(n) space  [recursive, comma-separated]
  v2. BFS (level order) — O(n) time  O(n) space  [queue-based]
"""
def serialize_v1(root: TreeNode) -> str:
   
    def dfs(node):
        if not node:
            return "N"
        return str(node.val) + "," +dfs(node.left) + "," + dfs(node.right)
    return dfs(root)

def deserialize_v1(data: str) -> TreeNode:
    vals = data.split(",")
    idx = 0

    def dfs():
        nonlocal idx
        if vals[idx] == "N":
            idx += 1
            return None
        node = TreeNode(int(vals[idx]))
        idx += 1
        node.left = dfs()
        node.right = dfs()
        return node

    return dfs()

from collections import deque
def serialize_v2(root: TreeNode) -> str:
    result = []

    queue = deque([root])
    while queue:
        node = queue.popleft()
        if not node:
           result.append("N")
           continue
        result.append(str(node.val))
        queue.append(node.left)
        queue.append(node.right)

    return ",".join(result)

def deserialize_v2(data: str) -> TreeNode:
    if not data:
        return None
    vals = data.split(",")
    root =  TreeNode(int(vals[0]))
    queue =  deque([root])
    i = 1
    while queue:
        node = queue.popleft()
        
        if vals[i] != "N":
            node.left = TreeNode(int(vals[i]))
            queue.append(node.left)
        i += 1
        if vals[i] != "N":
            node.right =  TreeNode(int(vals[i]))
            queue.append(node.right)
        i += 1
    return root

"""
Day 3 — LeetCode #11 Container With Most Water

Given n vertical lines where heights[i] is the height of line i,
find two lines that together with the x-axis form a container
that holds the most water.

heights=[1,8,6,2,5,4,8,3,7] → 49
heights=[1,1]                → 1

2 versions to solve:
  v1. Two pointers  — O(n) time  O(1) space  [move the shorter pointer inward]
  v2. Brute force   — O(n²) time O(1) space  [check all pairs]
"""
def max_water_v1(heights: list[int]) -> int:
    left = 0
    right = len(heights)-1
    area = 0
    while left < right:
        w = min(heights[left],heights[right])
        height =  right - left
        area = max(area, w*height)
        if heights[left] < heights[right]:
            left +=1
        else:
            right-=1
    return area

def max_water_v2(heights: list[int]) -> int:
    max_area = 0
    for i in range(len(heights)):
        for j in range(i+1,len(heights)):
            w =  j-i
            height =  min(heights[i],heights[j] )
            area =  w*height
            max_area = max(area, max_area)
    return max_area


"""
Day 4 — LeetCode #15 3Sum

Given an array, return all unique triplets that sum to zero.

nums=[-1,0,1,2,-1,-4] → [[-1,-1,2],[-1,0,1]]
nums=[0,0,0]           → [[0,0,0]]

2 versions to solve:
  v1. Sort + two pointers  — O(n²) time  O(1) space  [fix one, two-pointer the rest]
  v2. Sort + hashset       — O(n²) time  O(n) space  [fix one, use set for third]
"""
def three_sum_v1(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    result = []
    for i in range( len(nums)):
        if i > 0 and nums[i] == nums[i-1]:
            continue 
        left = i+1
        right =  len(nums)-1
        while left < right:
            sum = nums[i] + nums[left] +nums[right]
            if sum == 0:
                result.append([nums[i],nums[left] ,nums[right]])
                left += 1
                while left < right and nums[left] == nums[left-1]:
                    left += 1
            elif sum < 0:
                left += 1
            else:
                right -= 1
    return result

def three_sum_v2(nums: list[int]) -> list[list[int]]:
    nums.sort()
    result = []

    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i-1]:
            continue

        seen = set()
        for j in range(i+1, len(nums)):
            third = -nums[i] - nums[j]

            if third in seen:
                result.append([nums[i], third, nums[j]])
                while j+1 < len(nums) and nums[j] == nums[j+1]:
                    j += 1
            seen.add(nums[j])

    return result


"""
Day 5 — LeetCode #416 Partition Equal Subset Sum

Given a non-empty array of positive integers, return true if the array
can be partitioned into two subsets with equal sum.

nums=[1,5,11,5] → True   (1+5+5=11)
nums=[1,2,3,5]  → False

2 versions to solve:
  v1. DP (bottom-up)  — O(n×sum) time  O(sum) space  [dp[j] = can we make sum j]
  
"""
def can_partition_v1(nums: list[int]) -> bool:
    total = 0
    total = sum(nums)
    if total%2 != 0:
        return False
    else:
        target = total//2
        dp = [False] * (target+1)
        dp[0] = True

        for num in nums:
            for j in range(target, num-1, -1):
                dp[j] =  dp[j] or dp[j-num]
    return dp[target]

    
def can_partition_v2(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    memo = {}

    def dfs(i, remaining):
        if remaining == 0:
            return True
        if remaining < 0 or i == len(nums):
            return False
        if (i, remaining) in memo:
            return memo[(i, remaining)]
        
        # take nums[i] or skip it
        memo[(i, remaining)] = dfs(i+1, remaining-nums[i]) or dfs(i+1, remaining)
        return memo[(i, remaining)]

    return dfs(0, target)
