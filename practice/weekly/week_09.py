"""Week 9 — Revision (Week 7 + Week 8, no hints, no solutions)"""

"""
Day 1
"""

"""
#124 Binary Tree Maximum Path Sum  [Hard]

A path in a binary tree is a sequence of nodes where each pair of adjacent
nodes has an edge. Return the maximum path sum.

    1
   / \
  2   3   → 6

  -10
  /  \
 9   20
    /  \
   15   7  → 42
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root: TreeNode) -> int:
    best = float('-inf')

    def dfs(node:TreeNode):
        nonlocal best

        if not node:
            return 0

        left =  max(dfs(node.left),0)#
        right =  max(dfs(node.right),0)
        best = max((node.val + left +right),best)

        return node.val + max(left,right)
    dfs(root)
    return best



"""
#297 Serialize and Deserialize Binary Tree  [Hard]

Design an algorithm to serialize a binary tree to a string and
deserialize that string back to the tree.

    1
   / \
  2   3
     / \
    4   5

serialize → "1,2,N,N,3,4,N,N,5,N,N"
"""
def serialize(root: TreeNode) -> str:
    def dfs(node):
        if not node:
            return 'N'

        return f"{node.val},{dfs(node.left)},{dfs(node.right)}"
    
    return dfs(root)


def deserialize(data: str) -> TreeNode:
    values =  iter(data.split(","))

    def dfs():
        val =  next(values)
        if val == 'N':
            return None
        node = TreeNode()
        node.val = int(val)
        node.left = dfs()
        node.right = dfs()
        return node
    
    return dfs()
        


"""
Day 2
"""

"""
#11 Container With Most Water  [Medium]

Given heights of vertical lines, find two lines that hold the most water.

heights=[1,8,6,2,5,4,8,3,7] → 49
"""
def max_water_brute(heights: list[int]) -> int:
    max_area = 0

    for i in range(len(heights)-1):
        for j in range(i+1,len(heights)):
            width = j-i
            height = min(heights[i],heights[j])
            max_area = max(max_area,width*height)
    return max_area

def max_water(heights:list[int]) -> int:
    left = 0 
    right = len(heights)-1
    max_area = 0
    while left < right:
        h = min(heights[left],heights[right])
        w = right - left
        max_area = max(max_area, h*w)
        if heights[left] <= heights[right]:
            left += 1
        else:
            right -= 1
    return max_area


"""
#15 3Sum  [Medium]

Given an array, return all unique triplets that sum to zero.

nums=[-1,0,1,2,-1,-4] → [[-1,-1,2],[-1,0,1]]
"""
def three_sum_brute(nums: list[int]) -> list[list[int]]:
    seen = set()
    for i in range(len(nums)-2):
        for j in range(i+1,len(nums)-1):
            for k in range(j+1,len(nums)):
                if nums[i]+nums[j]+nums[k] == 0:
                    triplet = tuple(sorted([nums[i],nums[j],nums[k]]))
                    seen.add(triplet)
    return [list(t) for t in seen]
        
def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res = []
    for i in range(len(nums)-2):
        if i >0 and nums[i] == nums[i-1]:
            continue
        l = i+1
        r = len(nums)-1
        while l < r :
            if nums[i] + nums[l] + nums[r] == 0:
                res.append([ nums[i] , nums[l] , nums[r]])
                l += 1
                r -= 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
            else:
                if nums[l]+nums[r] + nums[i] > 0:
                    r -= 1
                else:
                    l += 1
                   
    
    return res

"""
Day 3
"""

"""
#416 Partition Equal Subset Sum  [Medium]

Return true if the array can be partitioned into two subsets with equal sum.

nums=[1,5,11,5] → True
nums=[1,2,3,5]  → False
"""
def can_partition(nums: list[int]) -> bool:
    pass


"""
#128 Longest Consecutive Sequence  [Medium]

Return the length of the longest consecutive sequence. Must be O(n).

nums=[100,4,200,1,3,2] → 4
"""
def longest_consecutive(nums: list[int]) -> int:
    pass


"""
Day 4
"""

"""
#23 Merge K Sorted Lists  [Hard]

Given k sorted linked lists, merge them into one sorted linked list.

lists=[[1,4,5],[1,3,4],[2,6]] → [1,1,2,3,4,4,5,6]
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_lists(lists: list[ListNode]) -> ListNode:
    pass


"""
#79 Word Search  [Medium]

Return true if the word exists in the grid using adjacent cells.

board=[["A","B","C","E"],
       ["S","F","C","S"],
       ["A","D","E","E"]]
word="ABCCED" → True
word="ABCB"   → False
"""
def word_search(board: list[list[str]], word: str) -> bool:
    pass


"""
Day 5
"""

"""
#48 Rotate Image  [Medium]

Rotate an n×n matrix 90 degrees clockwise in-place.

[[1,2,3],      [[7,4,1],
 [4,5,6],  →   [8,5,2],
 [7,8,9]]       [9,6,3]]
"""
def rotate(matrix: list[list[int]]) -> None:
    pass


"""
#139 Word Break  [Medium]

Return true if s can be segmented into dictionary words.

s="leetcode", wordDict=["leet","code"] → True
s="catsandog", wordDict=["cats","dog","sand","and","cat"] → False
"""
def word_break(s: str, wordDict: list[str]) -> bool:
    pass
