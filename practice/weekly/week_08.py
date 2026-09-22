"""Week 8 — Daily Practice"""

"""
Day 1 — LeetCode #128 Longest Consecutive Sequence

Given an unsorted array of integers, return the length of the longest
consecutive sequence. Must be O(n).

nums=[100,4,200,1,3,2] → 4  ([1,2,3,4])
nums=[0,3,7,2,5,8,4,6,0,1] → 9

2 versions to solve:
  v1. HashSet          — O(n) time  O(n) space  [only start sequence from n where n-1 not in set]
  v2. Sort             — O(n log n) time  O(1) space  [sort then scan]
"""
def longest_consecutive_v1(nums: list[int]) -> int:
    num_set = set(nums)
    max_count =0
    count = 0
    for n in num_set:
        if n-1 not in num_set:
            count = 1
            while n+count in num_set:
                count+=1
            max_count = max(count, max_count)
    return max_count


def longest_consecutive_v2(nums: list[int]) -> int:
    if not nums:
        return 0
    
    nums = sorted(nums)
    max_count = 1
    count = 1
    for i in range(len(nums)-1):
        if nums[i] == nums[i+1]:
            continue
        elif nums[i+1] == nums[i]+1:
            count +=1
            max_count = max(max_count, count)
        else:
            count = 1
    return max_count


"""
Day 2 — LeetCode #23 Merge K Sorted Lists

Given k sorted linked lists, merge them into one sorted linked list.

lists=[[1,4,5],[1,3,4],[2,6]] → [1,1,2,3,4,4,5,6]
lists=[]                       → []

2 versions to solve:
  v1. Min heap         — O(n log k) time  O(k) space  [always pop smallest from heap]
  v2. Divide and conquer — O(n log k) time  O(log k) space  [merge pairs recursively]
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import heapq
def merge_k_lists_v1(lists: list[ListNode]) -> ListNode:
    dummy = ListNode(0)
    curr =  dummy
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    while heap:
        val, i, node =  heapq.heappop(heap)
        curr.next =  node
        curr =  curr.next
        if node.next:
            heapq.heappush(heap, ( node.next.val, i, node.next))

    return dummy.next
        

def merge_k_lists_v2(lists: list[ListNode]) -> ListNode:
    if not lists:
        return None

    while len(lists) > 1:
        merged = []
        for i in range(0,len(lists),2):
            l1 = lists[i]
            l2 = lists[i+1] if i+1 < len(lists) else None
            merged.append(merge_two_lists(l1,l2))
        lists = merged
    return lists[0]

def merge_two_lists(l1,l2):
    dummy = ListNode(0)
    curr = dummy
    while l1 and l2:
        if l1.val < l2.val:
            curr.next = l1
            l1 = l1.next
        else:
            curr.next = l2
            l2 = l2.next
    curr.next = l1 or l2
    return dummy.next

"""
Day 3 — LeetCode #79 Word Search

Given an m×n grid of characters and a word, return true if the word
exists in the grid. The word must be formed by sequentially adjacent cells
(horizontally or vertically). The same cell may not be used more than once.

board=[["A","B","C","E"],
       ["S","F","C","S"],
       ["A","D","E","E"]]
word="ABCCED" → True
word="SEE"    → True
word="ABCB"   → False

2 versions to solve:
  v1. Backtracking DFS  — O(m×n×4^L) time  O(L) space  [mark visited, unmark on backtrack]
  v2. Same + early exit — O(m×n×4^L) time  O(L) space  [check letter frequency first]
"""
def word_search_v1(board: list[list[str]], word: str) -> bool:
    row = len(board)
    col = len(board[0])
   
    if not board:
        return True
    def dfs(r,c,i):
        if i == len(word):
            return True
        if r < 0  or c< 0 or r>= row or c >= col or board[r][c] != word[i]:
            return False
        tmp =  board[r][c]
        board[r][c] = "#"
        found = (dfs(r+1,c,i+1)) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1)
        board[r][c] = tmp
        return found
    
    for r in range(row):
        for c in range(col):
            if dfs(r,c, 0):
                return True
    return False
from collections import Counter
def word_search_v2(board: list[list[str]], word: str) -> bool:
    board_count = Counter( c for row in board for c in row)
    word_count =  Counter(word)

    for c,count in  word_count.items():
        if board_count[c] < count:
            return False

    row,col =  len(board), len(board[0])
    def dfs(r,c,i):
        if i == len(word):
            return True
        if r < 0  or r >= row or c < 0 or c >= col or board[r][c] != word[i] :
            return False
        tmp = board[r][c]
        board[r][c] =  '#'
        found =  dfs(r+1,c, i+1) or dfs (r-1,c,i+1) or dfs(r,c+1, i+1) or dfs(r,c-1, i+1)
        board[r][c] = tmp
        return found

    for r in range(row):
        for c in range(col):
            if dfs(r,c,0):
                return True
    return False
         


"""
Day 4 — LeetCode #48 Rotate Image

Rotate an n×n matrix 90 degrees clockwise in-place.

[[1,2,3],      [[7,4,1],
 [4,5,6],  →   [8,5,2],
 [7,8,9]]       [9,6,3]]

2 versions to solve:
  v1. Transpose + reverse rows  — O(n²) time  O(1) space  [flip diagonal, then flip horizontal]
  v2. Layer by layer rotation   — O(n²) time  O(1) space  [rotate 4 cells at a time]
"""
def rotate_v1(matrix: list[list[int]]) -> None:
    row,col =  len(matrix), len(matrix[0])
    for r in range(row):
        for c in range(r+1,col):
            matrix[r][c],matrix[c][r] = matrix[c][r],matrix[r][c]
    for r in range(row):
        for c in range(col//2):
            matrix[r][c], matrix[r][col-1-c] = matrix[r][col-1-c], matrix[r][c]
    return matrix        
     

def rotate_v2(matrix: list[list[int]]) -> None:
    n= len(matrix)

    for r in range(n//2):
        for c in range(r, n-1-r):
            temp = matrix[r][c]
            matrix[r][c] = matrix[n-1-c][r]
            matrix[n-1-c][r]=matrix[n-1-r][n-1-c]
            matrix[n-1-r][n-1-c]=matrix[c][n-1-r]
            matrix[c][n-1-r] = temp
            
    return matrix



"""
Day 5 — LeetCode #139 Word Break

Given a string s and a dictionary of strings wordDict, return true if s
can be segmented into a space-separated sequence of dictionary words.

s="leetcode",  wordDict=["leet","code"]        → True
s="applepenapple", wordDict=["apple","pen"]    → True
s="catsandog",  wordDict=["cats","dog","sand","and","cat"] → False

2 versions to solve:
  v1. DP bottom-up    — O(n²) time  O(n) space  [dp[i] = can we break s[:i]]
  v2. DP top-down     — O(n²) time  O(n) space  [memo + recursion]
"""
def word_break_v1(s: str, wordDict: list[str]) -> bool:
    word_set = set(wordDict)
    dp = [False]*(len(s)+1)
    dp[0] = True

    for i in range(1, len(s)+1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[len(s)] 

def word_break_v2(s: str, wordDict: list[str]) -> bool:
    word_set = set(wordDict)
    memo = {}

    def dfs(i):
        if i ==len(s):
            return True
        if i in memo:
            return memo[i]
        for j in range(i+1,len(s)+1):
            if s[i:j] in word_set and dfs(j):
                memo[i] = True
                return True

        memo[i]=False
        return False
    return dfs(0)  
