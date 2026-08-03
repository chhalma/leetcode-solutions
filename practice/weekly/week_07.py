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
    pass

def max_path_sum_v2(root: TreeNode) -> int:
    pass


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
    pass

def deserialize_v1(data: str) -> TreeNode:
    pass

def serialize_v2(root: TreeNode) -> str:
    pass

def deserialize_v2(data: str) -> TreeNode:
    pass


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
    pass

def max_water_v2(heights: list[int]) -> int:
    pass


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
    pass

def three_sum_v2(nums: list[int]) -> list[list[int]]:
    pass


"""
Day 5 — LeetCode #416 Partition Equal Subset Sum

Given a non-empty array of positive integers, return true if the array
can be partitioned into two subsets with equal sum.

nums=[1,5,11,5] → True   (1+5+5=11)
nums=[1,2,3,5]  → False

2 versions to solve:
  v1. DP (bottom-up)  — O(n×sum) time  O(sum) space  [dp[j] = can we make sum j]
  v2. DP (top-down)   — O(n×sum) time  O(n×sum) space [memo with (index, remaining)]
"""
def can_partition_v1(nums: list[int]) -> bool:
    pass

def can_partition_v2(nums: list[int]) -> bool:
    pass
