"""Week 6 — Revision (Week 4 + Week 5, no hints, no solutions)"""

"""
Day 1
"""

"""
#572 Subtree of Another Tree  [Easy]

Given roots of two binary trees root and subRoot, return true if
there is a subtree of root with the same structure and node values as subRoot.

root=[3,4,5,1,2], subRoot=[4,1,2] → True
root=[3,4,5,1,2,null,null,null,null,0], subRoot=[4,1,2] → False
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_subtree(root: TreeNode, subRoot: TreeNode) -> bool:
    def same_tree(s,t):
        if not s and not t:
            return True
        if  not s or not t:
            return False
        return s.val == t.val and same_tree(s.left, t.left) and same_tree(s.right, t.right)

    if not root:
        return False
    if same_tree(root, subRoot):
        return True
    return is_subtree(root.left, subRoot) or is_subtree(root.right, subRoot)



"""
#235 Lowest Common Ancestor of a BST  [Medium]

Given a BST and two nodes p and q, find their lowest common ancestor.

BST:        6
           / \
          2   8
         / \ / \
        0  4 7  9
          / \
         3   5

p=2, q=8 → 6
p=2, q=4 → 2
"""
def lca_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

    
    if p.val < root.val and q.val < root.val:
        return lca_bst(root.left, p, q)

    elif p.val > root.val and q.val > root.val:
        return lca_bst(root.right, p, q)
    else: return root
        

"""
Day 2
"""

"""
#102 Binary Tree Level Order Traversal  [Medium]

Return the level-order traversal of a binary tree's values.

    3
   / \
  9  20
    /  \
   15   7

→ [[3],[9,20],[15,7]]
"""
from collections import deque

def level_order(root: TreeNode) -> list[list[int]]:
    if not root:
        retrn []
    queue = deque([root])
    result = []
    while queue:
        level = []
        n =  len(queue)
        for i in range(n):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result




"""
#207 Course Schedule  [Medium]

There are n courses. prerequisites[i]=[a,b] means to take a you must take b first.
Return true if you can finish all courses (no cycle).

n=2, prerequisites=[[1,0]]       → True
n=2, prerequisites=[[1,0],[0,1]] → False
"""
def can_finish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    graph = {i:[] for i in range(numCourses) }

    in_degree = [0] * numCourses

    for a, b in prerequisites:
        graph[b].append(a)
        in_degree[a] += 1
    queue = deque()
    for i in range(numCourses):
        if in_degree[i] == 0:
            queue.append(i)
    taken = 0
    while queue:
        course =  queue.popleft()
        taken += 1
        for neighbour in  graph[course]:
            in_degree[neighbour] -= 1
            if in_degree[neighbour] == 0:
                queue.append(neighbour)

    return taken == numCourses

def can_finish_letters(courses, prerequisites):    

    graph = {c:[] for c in courses}
    in_degree = {c:0 for c in courses}

    for a,b in prerequisites:
        graph[b].append(a)
        in_degree[a]  += 1

    queue = deque()
    for c in courses:
        if in_degree[c] == 0:
            queue.append(c)

    taken = 0
    while queue :
        course =  queue.popleft()
        taken += 1
        for neighbour in graph[course]:
            in_degree[neighbour] -= 1
            if in_degree[neighbour] == 0:
                queue.append(neighbour)

    return taken == len(courses)  


"""
Day 3
"""

"""
#46 Permutations  [Medium]

Given an array of distinct integers, return all possible permutations.

nums=[1,2,3] → [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
"""
def permute(nums: list[int]) -> list[list[int]]:
    pass


"""
#238 Product of Array Except Self  [Medium]

Given an integer array nums, return an array where each element is the
product of all elements except itself. Must be O(n) time, no division.

nums=[1,2,3,4] → [24,12,8,6]
"""
def product_except_self(nums: list[int]) -> list[int]:
    pass


"""
Day 4
"""

"""
#33 Search in Rotated Sorted Array  [Medium]

A sorted array was rotated at some pivot. Search for target. Return index or -1.

nums=[4,5,6,7,0,1,2], target=0 → 4
nums=[4,5,6,7,0,1,2], target=3 → -1
"""
def search(nums: list[int], target: int) -> int:
    pass


"""
#98 Validate Binary Search Tree  [Medium]

Given a binary tree, determine if it is a valid BST.

    2
   / \
  1   3  → True
"""
def is_valid_bst(root: TreeNode) -> bool:
    pass


"""
Day 5
"""

"""
#39 Combination Sum  [Medium]

Given candidates and a target, return all combinations that sum to target.
Same number can be used unlimited times.

candidates=[2,3,6,7], target=7 → [[2,2,3],[7]]
"""
def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    pass


"""
#300 Longest Increasing Subsequence  [Medium]

Return the length of the longest strictly increasing subsequence.

nums=[10,9,2,5,3,7,101,18] → 4
"""
def length_of_lis(nums: list[int]) -> int:
    pass
