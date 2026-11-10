# Week 10: System Design Intensive

This five-day week is focused entirely on system design interview preparation. Spend about 90 minutes per day: 20 minutes learning or reviewing, 50 minutes designing, and 20 minutes explaining your decisions out loud.

The goal is not to memorize one perfect architecture. The goal is to build a repeatable interview process:

1. Clarify the requirements.
2. Estimate traffic and storage.
3. Define APIs and important data.
4. Draw the first simple architecture.
5. Walk through a read and a write request.
6. Find bottlenecks and scale the relevant component.
7. Discuss reliability, consistency, security, and tradeoffs.

## Daily Schedule

### Day 1: Foundations and Estimation

Review:

- Functional versus non-functional requirements
- Availability, latency, throughput, durability, and consistency
- Requests per second, storage, bandwidth, and cache-size estimates
- Load balancers, application servers, databases, caches, queues, and object storage

Practice: estimate the scale of a URL shortener. Write down your assumptions before calculating.

Deliverable: one page containing your estimation formulas and a basic architecture diagram.

### Day 2: URL Shortener

Design a URL-shortening service.

Cover:

- `POST /urls` and `GET /{short_code}`
- Short-code generation and collision handling
- Redirect latency
- Cache strategy
- Expiration and abuse prevention
- Read-heavy scaling

Deliverable: a 10-minute explanation plus a list of three tradeoffs.

### Day 3: Rate Limiter and News Feed

Spend the first half designing a distributed rate limiter for an API platform.

Cover:

- Per-user, per-IP, and per-endpoint limits
- Token bucket versus sliding window
- Atomic updates across multiple application servers
- Redis or another low-latency shared store
- Behavior during store failure
- Headers and error responses

Then design a social-media news feed.

Cover:

- Follow relationships and post creation
- Fan-out-on-write versus fan-out-on-read
- Timeline ranking and pagination
- Hot users and celebrity accounts
- Caching and feed freshness
- Event queues and retry behavior

Deliverable: rate-limiter pseudocode, plus a feed read path, write path, and two scaling bottlenecks with solutions.

### Day 4: File Storage, Chat, and Video Concepts

Spend 45 minutes designing a service similar to Google Drive for uploading and downloading files. Use the remaining time to review the chat and video-streaming design notes below.

Cover:

- Metadata storage versus blob storage
- Multipart and resumable uploads
- Download authorization
- Sharing permissions
- Replication, durability, and deletion
- Virus scanning and asynchronous processing

Deliverable: API list, metadata schema, upload flow, and download flow. Also write three differences between a chat system and a video-streaming system.

### Day 5: Mock Interview and Review

Choose one problem at random:

- Chat or messaging system
- Search autocomplete
- Video streaming platform
- Ride matching or delivery matching

Use a 45-minute timer:

- 0-5 minutes: clarify requirements
- 5-10 minutes: estimate scale
- 10-18 minutes: APIs and data model
- 18-32 minutes: high-level design and request flows
- 32-40 minutes: bottlenecks, reliability, and tradeoffs
- 40-45 minutes: summarize and answer follow-up questions

Afterward, score yourself from 1 to 5 on requirements, estimation, API design, architecture, tradeoffs, and communication. If time remains, do a second 30-minute design without looking at notes using a different problem.

Write a final review:

```text
Strongest area:
Biggest gap:
One tradeoff I explained well:
One bottleneck I missed:
Next design to practise:
```

## Interview Checklist

Before finishing any design, check:

- Did I clarify what is in scope?
- Did I state traffic, storage, and latency assumptions?
- Did I separate APIs, data, and services?
- Did I explain one complete read path and one write path?
- Did I identify the likely bottleneck?
- Did I discuss failures and retries?
- Did I explain consistency choices?
- Did I mention security, privacy, or abuse prevention where relevant?
- Did I state tradeoffs instead of presenting choices as universally correct?

## Core Concepts to Know

- Horizontal versus vertical scaling
- SQL versus NoSQL
- Replication, partitioning, and sharding
- Strong versus eventual consistency
- Cache-aside and cache invalidation
- Queues, workers, retries, and dead-letter queues
- Idempotency and deduplication
- Rate limiting and backpressure
- Observability: logs, metrics, tracing, and alerts
- Availability, durability, and disaster recovery

For every design, start simple. Add a cache, queue, replica, or shard only when a stated requirement or bottleneck justifies it.

## Design Notes

### 1. URL Shortener

Functional requirements:

- Create a short URL from a long URL.
- Redirect a short code to the original URL.
- Treat custom aliases, expiration, and analytics as optional extensions.

Suggested APIs:

```text
POST /urls              body: { original_url, expires_at? }
GET  /{short_code}      returns an HTTP redirect
```

Store the durable mapping in a database:

```text
short_code -> original_url, created_at, expires_at, owner_id
```

Use a unique ID generator followed by Base62 encoding when collision avoidance is important. Cache popular redirects. The service is read-heavy, so optimize the redirect path for low latency and use a database fallback on a cache miss.

Important tradeoff: hashing is simple but requires collision detection; an allocated ID avoids collisions but requires an ID-generation strategy.

### 2. News Feed

Core data:

```text
posts(post_id, author_id, content, created_at)
follows(follower_id, followee_id)
feed_entries(user_id, post_id, created_at)
```

The main design choice is fan-out:

- Fan-out on write gives fast reads but is expensive for accounts with millions of followers.
- Fan-out on read makes writes cheaper but can make feed reads slow.
- A hybrid approach pushes ordinary users' posts and merges celebrity posts at read time.

Use a queue and workers for asynchronous fan-out. Keep feed pagination based on a stable cursor rather than an offset so new posts do not cause duplicates or skips.

### 3. Distributed Rate Limiter

Place the limiter at the API gateway or request middleware, before expensive application work. A shared low-latency store is needed when requests can reach many application servers.

Common algorithms:

- Fixed window: simplest, but allows bursts at window boundaries.
- Sliding-window log: accurate, but stores every request.
- Sliding-window counter: lower memory, but approximate.
- Token bucket: supports controlled bursts and is often a good API default.

Redis `INCR` with `EXPIRE` implements a fixed-window counter. A true sliding-window counter combines the current count with a weighted count from the previous window. Use an atomic command or Lua script when checking and updating multiple values together.

Return `429 Too Many Requests` and include useful limit, remaining, and retry information where appropriate. Decide explicitly whether the system fails open or fails closed if the limiter store is unavailable.

### 4. Chat System

Use persistent WebSocket connections for real-time delivery. A connection service maps a user to the server holding that user's connection. Messages should be written durably before acknowledging successful send.

Typical flow:

```text
Client -> Chat service -> durable message store
                       -> queue -> delivery worker -> recipient connection
```

For offline users, retain the message and send a push notification. Use a per-conversation sequence number to preserve ordering within a conversation. Do not assume a globally sortable timestamp alone guarantees message ordering.

For group chat, compare fan-out-on-write with storing one message and tracking each member's read position. The right choice depends on group size, read latency, and storage cost.

### 5. Video Streaming

Separate video blobs from metadata:

- Object storage for original and encoded video files.
- A relational or document database for title, owner, permissions, and processing state.
- A queue for transcoding jobs.
- A CDN for video segments.

Upload flow:

```text
Client -> upload service -> object storage -> queue
                                         -> transcoding workers
                                         -> encoded segments + metadata
```

Encode several resolutions and package the result for adaptive streaming, such as HLS or DASH. The client downloads a manifest and selects segments based on current bandwidth. Keep the CDN in front of object storage so popular content does not overload the origin.

View counts and likes can usually be eventually consistent. The actual video and permission checks require stronger correctness guarantees.

## Five-Minute Summary Format

End every practice design with this summary:

```text
Requirements: what the system must do
Scale: the main traffic and storage assumptions
Architecture: the major services and data stores
Read path: how a user reads or consumes data
Write path: how new data enters the system
Bottleneck: the first component likely to fail or slow down
Tradeoff: the key decision and the alternative considered
```
