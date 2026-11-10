"""Week 10 — System Design Interview Prep

Framework for every problem (use this every time):
  1. Requirements     — Functional (what it does) + Non-functional (scale, latency, availability)
  2. Capacity         — DAU, QPS, storage estimates
  3. High-Level       — Draw the boxes: client → load balancer → app servers → DB/cache
  4. Deep Dive        — Pick 2-3 components and go deeper
  5. Trade-offs       — SQL vs NoSQL, consistency vs availability, push vs pull

Do NOT jump to components. Start with requirements and scale every time.
"""


# ─────────────────────────────────────────────────────────────
"""
Day 1 — Design a URL Shortener (TinyURL)  [Classic — always asked first]

User types a long URL → gets a short URL (e.g. tinyurl.com/abc123)
User visits short URL → gets redirected to the original

FUNCTIONAL REQUIREMENTS (write these out):
  - Shorten a URL
  - Redirect short URL to original
  - (Optional) custom alias, expiry, analytics

NON-FUNCTIONAL REQUIREMENTS:
  - High availability (redirects must never go down)
  - Low latency reads (< 10ms redirect)
  - Writes can be slightly slower

CAPACITY ESTIMATES:
  - 100M URLs created per day  → ~1200 writes/sec
  - 10:1 read/write ratio      → ~12,000 reads/sec
  - avg URL = 100 bytes        → 100M * 100B = 10GB/day storage

KEY DESIGN DECISIONS TO ANSWER:
  Q1. How do you generate the short code?
      → Hash (MD5/SHA256, take first 6 chars) — collision risk
      → Base62 encode a unique ID (better) — no collision, predictable

  Q2. Where do you store the mapping?
      → Key-Value store (Redis for reads, PostgreSQL for persistence)
      → Schema: short_code → { original_url, created_at, user_id }

  Q3. How do you handle redirects at scale?
      → Cache hot URLs in Redis (LRU eviction)
      → CDN edge nodes for global low latency

  Q4. How do you scale writes?
      → ID generator service (Snowflake / ticket server) to avoid collisions

HIGH-LEVEL DIAGRAM (sketch this in interview):
  Client → Load Balancer → App Servers → [Write: DB (Postgres)]
                                        → [Read: Cache (Redis) → DB fallback]

TRADE-OFFS:
  - Hash vs ID: hash is stateless but has collisions; ID is safe but needs central counter
  - SQL vs NoSQL: SQL for ACID on write; NoSQL/Redis for fast reads
  - Eventual consistency OK for reads (stale redirect for 1s is fine)
"""


# ─────────────────────────────────────────────────────────────
"""
Day 2 — Design Twitter / News Feed  [Hard — multi-component]

User posts a tweet → followers see it in their feed
User opens app → sees a ranked feed of recent tweets

FUNCTIONAL REQUIREMENTS:
  - Post a tweet
  - Follow/unfollow users
  - View home timeline (feed)
  - (Optional) like, retweet, search

NON-FUNCTIONAL REQUIREMENTS:
  - 300M DAU, celebrities with 100M+ followers
  - Feed load < 200ms
  - Tweets are immutable once posted

CAPACITY ESTIMATES:
  - 300M DAU, each posts ~1 tweet/day = 300M writes/day = ~3500 writes/sec
  - Each user reads feed ~5x/day = 1.5B reads/day = ~17,000 reads/sec
  - Tweet = 140 chars + metadata ≈ 300 bytes
  - 300M * 300B = 90GB/day storage

KEY DESIGN DECISIONS TO ANSWER:
  Q1. How do you generate the home feed?
      → PUSH (fanout on write): when Alice tweets, push to all followers' feed caches
        + Fast reads  — Bad for celebrities (100M followers = 100M writes per tweet)
      → PULL (fanout on read): store tweets in DB, query on load
        + Simple writes  — Slow reads, expensive queries
      → HYBRID: push for regular users, pull for celebrities  ← correct answer

  Q2. How do you store tweets?
      → Tweets table (tweet_id, user_id, content, timestamp) — sharded by tweet_id
      → Follows table (follower_id, followee_id) — sharded by follower_id

  Q3. How do you rank the feed?
      → Simple: reverse chronological (timestamp)
      → Complex: ML ranking model (engagement signals) — mention as extension

  Q4. How do you handle hot celebrities?
      → Pull their tweets separately, merge at read time with the cached fanout feed

HIGH-LEVEL DIAGRAM:
  Post tweet: Client → API → Tweet Service → DB + Message Queue (Kafka)
                                           → Fanout Worker → Feed Cache (Redis per user)

  Read feed: Client → API → Feed Service → Redis feed cache → merge celebrity tweets

TRADE-OFFS:
  - Fanout on write: fast reads, expensive for celebrities
  - Fanout on read: simple, slow for users with many followees
  - Hybrid is the real-world answer (Twitter/Instagram both use this)
"""


# ─────────────────────────────────────────────────────────────
"""
Day 3 — Design a Rate Limiter  [Medium — infra/system level]

Block a user/IP from making too many API requests in a time window.
e.g. max 100 requests per user per minute.

FUNCTIONAL REQUIREMENTS:
  - Limit requests per user/IP within a time window
  - Return HTTP 429 when limit exceeded
  - (Optional) different limits per endpoint, per user tier

NON-FUNCTIONAL REQUIREMENTS:
  - Very low latency (adds overhead to every request)
  - Distributed — must work across multiple app servers
  - Accurate (no double-spend, no false positives)

KEY DESIGN DECISIONS TO ANSWER:
  Q1. Which algorithm?
      → Fixed window counter: simple but burst at boundary (100 at :59, 100 at :01)
      → Sliding window log: accurate but O(requests) memory
      → Sliding window counter: approximation, fixed + prev window weighted  ← best balance
      → Token bucket: smooth out bursts, good for APIs

  Q2. Where do you store counters?
      → Redis (atomic INCR + EXPIRE) — distributed, fast, TTL built-in
      → Local memory per server — fast but inconsistent across servers

  Q3. Where does the limiter live?
      → API Gateway / Middleware — before the request hits app servers
      → Centralized Redis counter shared by all app servers

  REDIS PATTERN (sliding window counter):
      key = f"ratelimit:{user_id}:{current_window}"
      count = INCR key
      if count == 1: EXPIRE key 60
      if count > limit: return 429

  Q4. Race conditions?
      → Redis INCR is atomic — safe
      → Lua scripts for multi-step operations

HIGH-LEVEL DIAGRAM:
  Client → API Gateway (rate limiter middleware) → App Servers
                ↓
           Redis Cluster (counters)

TRADE-OFFS:
  - Fixed window: simple, has edge burst problem
  - Token bucket: allows short bursts, good for most APIs
  - Sliding log: most accurate, most memory
  - Redis vs local: Redis = consistent across servers; local = faster but inaccurate
"""


# ─────────────────────────────────────────────────────────────
"""
Day 4 — Design WhatsApp / Chat System  [Hard — real-time]

Users send messages to each other in real-time (1-1 and group chat).

FUNCTIONAL REQUIREMENTS:
  - 1-1 messaging
  - Group chat (up to 100 members)
  - Message delivery status (sent, delivered, read)
  - (Optional) media, voice, last seen

NON-FUNCTIONAL REQUIREMENTS:
  - 50M DAU, 50B messages/day
  - Low latency delivery (< 500ms)
  - Messages must not be lost (durability)
  - Ordering within a conversation must be preserved

CAPACITY ESTIMATES:
  - 50B messages/day = ~580,000 messages/sec
  - avg message = 100 bytes → 5TB/day
  - Store messages for 30 days → 150TB

KEY DESIGN DECISIONS TO ANSWER:
  Q1. How do you deliver messages in real-time?
      → WebSocket (persistent connection) — both sender and receiver
      → Long polling / SSE are fallbacks for older clients
      → Each chat server maintains WebSocket connections
      → Connection service maps user_id → which chat server they're on

  Q2. What if the recipient is offline?
      → Store message in DB, mark as "pending"
      → Push notification (APNs / FCM) to wake up the client
      → On reconnect, client fetches pending messages

  Q3. How do you store messages?
      → Append-only log (Cassandra is ideal — write-heavy, time-ordered)
      → Schema: (conversation_id, message_id, sender_id, content, timestamp)
      → Shard by conversation_id

  Q4. Group chat fanout?
      → When message sent to group, copy it to each member's inbox (fanout on write)
      → OR store once, each member tracks their "read position" (fanout on read)

  Q5. Message ordering?
      → Use sequence number per conversation (atomic counter in Redis)
      → Snowflake IDs encode timestamp → sortable globally

HIGH-LEVEL DIAGRAM:
  Client A ←WebSocket→ Chat Server 1 → Message Queue (Kafka)
                              ↓                    ↓
                    Presence Service         Message DB (Cassandra)
                    Connection Service       Push Notification Service
  Client B ←WebSocket→ Chat Server 2

TRADE-OFFS:
  - WebSocket vs polling: WS for real-time, polling for fire-and-forget
  - SQL vs Cassandra: Cassandra wins for time-series append-only workloads
  - Fanout on write (fast reads) vs fanout on read (efficient storage for groups)
"""


# ─────────────────────────────────────────────────────────────
"""
Day 5 — Design YouTube / Video Streaming  [Hard — storage + CDN]

Users upload videos. Users watch videos. Subscribed users see new uploads.

FUNCTIONAL REQUIREMENTS:
  - Upload video
  - Stream/watch video
  - Search videos
  - Like, comment, subscribe
  - Recommendations (mention as out of scope, extend if time)

NON-FUNCTIONAL REQUIREMENTS:
  - 2B MAU, 500 hours of video uploaded per minute
  - Smooth streaming (adaptive bitrate)
  - Global availability, low latency playback
  - Eventual consistency OK for likes/views count

CAPACITY ESTIMATES:
  - 500 hours/min uploaded = 30,000 hours/hour = ~720,000 hours/day
  - 1 min of 1080p ≈ 50MB → 1 hour ≈ 3GB
  - 720,000 * 3GB = ~2PB/day raw video
  - After encoding (multiple resolutions): ~3-5x storage

KEY DESIGN DECISIONS TO ANSWER:
  Q1. How does upload and processing work?
      → Client uploads raw video to object storage (S3 / GCS)
      → Upload triggers async job in queue (Kafka / SQS)
      → Transcoding workers encode video into multiple resolutions (360p/720p/1080p/4K)
      → Split into chunks (~10s segments) for adaptive streaming (HLS/DASH)
      → Store processed chunks back to object storage + update DB

  Q2. How does streaming work?
      → Client requests video → gets manifest file (list of chunks + URLs)
      → Player picks resolution based on bandwidth
      → Chunks served from CDN edge nodes (not origin)
      → CDN caches popular chunks for global low latency

  Q3. How do you store metadata vs video?
      → Video files → Object Storage (S3)
      → Metadata (title, description, views, uploader) → PostgreSQL / MySQL
      → Comments → Cassandra (write-heavy, append-only)
      → Search → Elasticsearch

  Q4. How do you handle view counts at scale?
      → Don't update DB on every view (too many writes)
      → Batch: increment in-memory counter, flush to DB every 60s
      → Or use stream processing (Kafka + Flink) to count in real-time

HIGH-LEVEL DIAGRAM:
  Upload: Client → Upload Service → Raw Storage (S3) → Queue → Transcoding Workers
                                                              → CDN Upload + DB update

  Watch:  Client → API → CDN (chunks) — cache hit
                       → Origin (S3) — cache miss, CDN populates

TRADE-OFFS:
  - Sync vs async transcoding: async is essential — transcoding takes minutes
  - HLS vs DASH: both adaptive, HLS better for Apple/iOS
  - Strong vs eventual consistency for view counts: eventual is fine
  - CDN cost: very expensive but non-negotiable for video at scale
"""
