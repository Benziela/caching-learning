# Python Caching Learning Project

## 📚 Course Overview
A hands-on guide to understanding caching in Python, from basic concepts to production-ready implementations. Learn when, why, and how to cache data effectively.

## 🎯 Learning Objectives
By the end of this course, you will:
- Understand what caching is and why it's essential
- Implement different caching strategies (LRU, TTL, Write-through, Write-back)
- Use Python's built-in caching decorators
- Work with Redis for distributed caching
- Cache database queries and API responses
- Understand cache invalidation strategies
- Build real-world caching solutions

## 📋 Prerequisites
- Python 3.10+ (3.11+ recommended)
- Docker and Docker Compose (for Redis)
- **uv** for package management
- Basic Python knowledge
- Understanding of decorators (helpful but not required)

### Installing uv
```bash
# Windows (PowerShell):
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 📖 Course Structure

### Module 1: Caching Fundamentals
- **Lesson 1.1**: What is Caching? (Why We Need It)
- **Lesson 1.2**: Cache Hit vs Cache Miss
- **Lesson 1.3**: Types of Caching (Memory, Disk, Distributed)
- **Lesson 1.4**: When to Use Caching (and When NOT to)

### Module 2: Basic Caching in Python
- **Lesson 2.1**: Python Dictionaries as Cache
- **Lesson 2.2**: functools.lru_cache Decorator
- **Lesson 2.3**: functools.cache (Python 3.9+)
- **Lesson 2.4**: Building Custom Cache Decorators

### Module 3: Cache Eviction Strategies
- **Lesson 3.1**: LRU (Least Recently Used)
- **Lesson 3.2**: LFU (Least Frequently Used)
- **Lesson 3.3**: FIFO (First In First Out)
- **Lesson 3.4**: TTL (Time To Live)
- **Lesson 3.5**: Comparing Strategies

### Module 4: Redis Caching
- **Lesson 4.1**: What is Redis?
- **Lesson 4.2**: Redis Setup with Docker
- **Lesson 4.3**: Basic Redis Operations (SET, GET, DEL)
- **Lesson 4.4**: Redis TTL and Expiration
- **Lesson 4.5**: Redis as Session Store

### Module 5: Advanced Caching Patterns
- **Lesson 5.1**: Cache-Aside Pattern
- **Lesson 5.2**: Read-Through Cache
- **Lesson 5.3**: Write-Through Cache
- **Lesson 5.4**: Write-Behind (Write-Back) Cache
- **Lesson 5.5**: Refresh-Ahead Cache

### Module 6: Database Query Caching
- **Lesson 6.1**: SQLAlchemy with Cache
- **Lesson 6.2**: Query Result Caching
- **Lesson 6.3**: Cache Warming Strategies
- **Lesson 6.4**: Handling Cache Invalidation

### Module 7: API Response Caching
- **Lesson 7.1**: FastAPI with Redis Cache
- **Lesson 7.2**: HTTP Cache Headers (ETag, Last-Modified)
- **Lesson 7.3**: CDN Caching Concepts
- **Lesson 7.4**: GraphQL Response Caching

### Module 8: Cache Invalidation
- **Lesson 8.1**: The "Hardest Problem" in Computing
- **Lesson 8.2**: Time-Based Invalidation
- **Lesson 8.3**: Event-Based Invalidation
- **Lesson 8.4**: Cache Stampede Prevention

### Module 9: Real-World Projects
- **Project 1**: User Profile Cache System
- **Project 2**: Product Catalog with Multi-Layer Cache
- **Project 3**: Rate Limiter with Redis
- **Project 4**: Distributed Cache for Microservices

### Module 10: Testing & Monitoring
- **Lesson 10.1**: Testing Cached Functions
- **Lesson 10.2**: Cache Hit Rate Monitoring
- **Lesson 10.3**: Performance Benchmarking
- **Lesson 10.4**: Production Best Practices

## 🚀 Quick Start

### 1. Setup Project
```bash
cd caching-learning

# Install uv (if not installed)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Create virtual environment and install dependencies
uv venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install project
uv pip install -e .
```

### 2. Start Redis (for later lessons)
```bash
docker-compose up -d
```

Services:
- Redis: `localhost:6379`
- Redis Commander (UI): `http://localhost:8081`

### 3. Run First Example
```bash
python examples/01-simple-cache/basic_dict_cache.py
```

## 📂 Project Structure
```
caching-learning/
├── README.md
├── GETTING-STARTED.md
├── pyproject.toml
├── .python-version
├── docker-compose.yml
├── Makefile
├── requirements.txt
├── lessons/
│   ├── module-1/           # Fundamentals
│   ├── module-2/           # Basic Python caching
│   ├── module-3/           # Eviction strategies
│   ├── module-4/           # Redis
│   └── ...
├── examples/
│   ├── 01-simple-cache/    # Dictionary & lru_cache
│   ├── 02-custom-cache/    # Custom decorators
│   ├── 03-redis-cache/     # Redis basics
│   ├── 04-api-cache/       # FastAPI caching
│   └── ...
└── projects/
    ├── user-profile-cache/
    ├── product-catalog/
    ├── rate-limiter/
    └── distributed-cache/
```

## 🎓 What You'll Build

### Simple Dictionary Cache
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_computation(n):
    # Computed once, cached for repeated calls
    return sum(i ** 2 for i in range(n))
```

### Redis Cache Decorator
```python
@redis_cache(ttl=300)  # Cache for 5 minutes
async def get_user(user_id: int):
    return await db.query_user(user_id)
```

### API Response Cache
```python
@app.get("/products/{id}")
@cache_response(ttl=60)
async def get_product(id: int):
    return {"id": id, "name": "Product"}
```

### Multi-Layer Cache
```python
# Memory → Redis → Database
@multi_layer_cache(
    memory_ttl=60,
    redis_ttl=300
)
def get_data(key):
    return expensive_db_query(key)
```

## 🌟 Key Concepts Covered

### Performance Gains
```
Without Cache:
Request → Database → Process → Response (300ms)

With Cache:
Request → Cache Hit → Response (1ms) ✅ 300x faster!
Request → Cache Miss → Database → Cache Update → Response (310ms)
```

### Real-World Examples

**1. E-commerce Product List**
- Cache product catalog: 90% cache hit rate
- Reduced DB load: 1000 queries/sec → 100 queries/sec
- Response time: 500ms → 5ms

**2. Social Media Feed**
- Cache user timeline: 95% cache hit rate
- Serve 10M requests with 500K DB queries
- Cost savings: $1000/month in DB resources

**3. API Rate Limiting**
- Track requests in Redis: 10,000 ops/sec
- Sub-millisecond lookups
- Distributed across servers

## 📊 Performance Comparison

| Operation | No Cache | Memory Cache | Redis Cache |
|-----------|----------|--------------|-------------|
| Simple lookup | 100ms | 0.001ms ⚡ | 1ms ⚡ |
| DB query | 50ms | 0.001ms ⚡ | 2ms ⚡ |
| API call | 500ms | 0.001ms ⚡ | 3ms ⚡ |
| Complex computation | 2000ms | 0.001ms ⚡ | 5ms ⚡ |

## 🔧 Tools & Libraries

- **functools** - Built-in caching decorators
- **Redis** - In-memory data structure store
- **redis-py** - Python Redis client
- **cachetools** - Advanced caching utilities
- **FastAPI** - Modern async web framework
- **SQLAlchemy** - ORM with caching support
- **pytest** - Testing framework
- **pytest-benchmark** - Performance testing

## 💡 Real-World Applications

### Companies Using Caching:
- **Netflix**: Caches movie metadata, user preferences
- **Twitter**: Caches tweets, timelines, trends
- **Amazon**: Product data, recommendations, sessions
- **Facebook**: Profile data, news feed, photos
- **Stack Overflow**: Questions, answers, user data

### Use Cases:
- 🛍️ E-commerce: Product catalogs, pricing, inventory
- 📱 Social Media: User profiles, feeds, notifications
- 🎮 Gaming: Leaderboards, player stats, game state
- 📊 Analytics: Dashboard data, reports, metrics
- 🔐 Auth: Session data, tokens, permissions
- 🌐 APIs: Response caching, rate limiting

## ⚠️ Common Pitfalls

### 1. **Caching Mutable Objects**
```python
# ❌ Bad: List can be modified
@lru_cache
def get_users():
    return [user1, user2]

# ✅ Good: Return immutable
@lru_cache
def get_users():
    return tuple([user1, user2])
```

### 2. **Not Invalidating Cache**
```python
# ❌ Bad: Stale data
cached_user = get_user(1)  # Cached
update_user(1, name="New")  # Cache not updated!

# ✅ Good: Invalidate on update
update_user(1, name="New")
cache.delete("user:1")  # Clear cache
```

### 3. **Caching Too Much**
```python
# ❌ Bad: Memory explosion
@lru_cache(maxsize=None)  # Unlimited!

# ✅ Good: Set reasonable limits
@lru_cache(maxsize=128)
```

## 🎯 Learning Path

**Beginner Path** (1-2 weeks):
1. Module 1: Fundamentals
2. Module 2: Basic Python caching
3. Examples 01-02
4. Project 1: User Profile Cache

**Intermediate Path** (2-3 weeks):
1. Modules 1-5
2. Examples 01-05
3. Projects 1-2

**Advanced Path** (4+ weeks):
1. All modules
2. All examples
3. All projects
4. Build your own caching library

## 📚 Additional Resources

- [Redis Documentation](https://redis.io/docs/)
- [Python functools](https://docs.python.org/3/library/functools.html)
- [Caching Strategies](https://aws.amazon.com/caching/best-practices/)
- [Cache-Aside Pattern](https://docs.microsoft.com/en-us/azure/architecture/patterns/cache-aside)
- [Redis Best Practices](https://redis.io/docs/management/optimization/)

## 🤝 Contributing

Found a bug or have suggestions? Open an issue or submit a pull request!

## 📄 License

MIT License - Feel free to use this for learning!

---

**Ready to speed up your applications?** Start with `GETTING-STARTED.md`! 🚀
