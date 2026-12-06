### Day 1: Foundations and Estimation

Review:

- Functional versus non-functional requirements
- Availability, latency, throughput, durability, and consistency
- Requests per second, storage, bandwidth, and cache-size estimates
- Load balancers, application servers, databases, caches, queues, and object storage

Practice: estimate the scale of a URL shortener. Write down your assumptions before calculating.

Deliverable: one page containing your estimation formulas and a basic architecture diagram.



# ###############



# URL Shortener — my design (write first, compare with week_01_answers.md Day 1 after)

Timer: 45 min. Do not open the notes until the timer ends.

## 1. Requirements
Functional:
- any URL need to be mapped correctly with a short url
- they need to be unique and idemponent

Non-functional:
- mapping url shoud be short
- need to server very fast
- need to have capacity to store for many years
- certain year age url can be slow but in reasonable time


Questions I would ask the interviewer:

- Do links expire?
- samelong URL twice: same code or new code?
- how many new url per day
- is URL shorten only for registered user or anonymous?

## 2. Capacity estimates (write assumptions first)
- Writes/day → writes/sec:
- Read:write ratio → reads/sec:
- Storage per record → storage/day, 5 years:
- Cache size (20% of daily reads):

## 3. API
-

## 4. Data model
-

## 5. High-level design (boxes and arrows, text is fine)

## 6. Walk through one write and one read

## 7. Deep dive
- Short code generation (how, collisions, length):
- Caching:
- Scaling the DB:

## 8. Trade-offs I'd mention

## After comparing with the notes — what I missed
-
