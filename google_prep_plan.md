# Google Interview Prep Plan

## Current Progress

You have built a strong algorithms base already:

- Core patterns covered: arrays/strings, two pointers, sliding window, hashmaps, binary search, trees, graphs, heaps, linked lists, DP, Dijkstra, backtracking.
- Weekly practice is complete through Week 8.
- Week 9 is prepared as a no-hints revision/mock week, but still has `pass` placeholders.
- Biggest current priority: convert solved patterns into interview-speed recall, especially on hard tree/graph/DP/backtracking problems.

## Weekly Structure

Use this rhythm each week:

| Day | Focus | Goal |
|---|---|---|
| Day 1 | Algorithms | 2 medium problems, timed |
| Day 2 | Algorithms | 1 medium + 1 hard or near-hard |
| Day 3 | System Design | One design problem end to end |
| Day 4 | Algorithms | Weak-pattern repair |
| Day 5 | ML Concepts | Review + explain concepts out loud |
| Day 6 | Mock Interview | 45 min coding + 15 min explanation review |
| Day 7 | Rest / Light Review | Re-read notes, no heavy solving |

## Immediate Next Week

### Week 10: System Design Intensive

Week 10 is a dedicated system-design week. Pause the normal algorithm and ML rotation during this week. Follow the detailed schedule in [system_design/week_1.md](system_design/week_1.md).

Target outcome: complete a 45-minute design interview calmly, explain tradeoffs clearly, and identify the first bottleneck before adding complexity.

### Day 1: Week 9 Trees

- `max_path_sum`
- `serialize`
- `deserialize`

Target: solve without looking at Week 7. After solving, compare only the pattern, not line-by-line code.

### Day 2: Two Pointers + DP

- `max_water`
- `three_sum`
- `can_partition`

Target: explain why each solution is optimal.

### Day 3: System Design

Design a URL shortener.

Cover:

- Requirements: functional and non-functional
- API design
- Data model
- Encoding strategy
- Read/write path
- Caching
- Rate limiting
- Scaling and bottlenecks

Deliverable: one page of notes plus a 5-minute spoken walkthrough.

### Day 4: Graph/Grid/Heap Review

- `longest_consecutive`
- `merge_k_lists`
- `word_search`

Target: finish each in 20-30 minutes.

### Day 5: ML Concepts

Review and explain:

- Train/validation/test split
- Bias vs variance
- Overfitting and regularization
- Precision, recall, F1, ROC-AUC
- Logistic regression
- Decision trees and random forests
- Gradient descent

Deliverable: write short answers as if the interviewer asks, "Explain this simply."

### Day 6: Final Week 9 Finish

- `rotate`
- `word_break`
- Redo the hardest missed problem from the week.

Target: no notes, no hints, clean explanation.

## Algorithm Priorities

Spend extra reps on:

- Trees: max path, serialize/deserialize, LCA, BST validation
- Graphs: course schedule, islands, word search, shortest path
- DP: coin change, word break, LIS, partition equal subset
- Backtracking: permutations, combination sum, word search
- Heap: top k, merge k lists, Dijkstra variants

For every problem, write these before coding:

1. Pattern
2. State/data structure
3. Complexity
4. Edge cases

## System Design Rotation

Use one problem per system design day:

1. URL shortener
2. Rate limiter
3. News feed
4. File storage service
5. Chat/messaging system
6. Video streaming platform
7. Search autocomplete
8. Ride matching or delivery matching

Practice structure:

1. Clarify requirements
2. Estimate scale
3. Define APIs
4. Design data model
5. Draw/read/write flow
6. Add cache/queue/storage choices
7. Discuss bottlenecks and tradeoffs

## ML Concepts Rotation

Use one ML day per week:

1. ML fundamentals and evaluation metrics
2. Regression and classification
3. Trees, ensembles, boosting
4. Neural networks basics
5. Feature engineering and data leakage
6. Recommendation systems
7. Embeddings and vector search
8. LLM basics, fine-tuning, RAG, evaluation

For each topic, prepare:

- Simple explanation
- When to use it
- Common failure modes
- How to evaluate it
- One practical example

## Daily Interview Habit

After each coding problem, write a 3-line review:

```text
Problem:
Pattern:
Mistake / lesson:
```

The goal is not just to solve more. The goal is to become fast at recognizing the shape of the problem and calm while explaining it.
