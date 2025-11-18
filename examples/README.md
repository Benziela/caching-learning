# Examples Directory

## 📂 Overview

This directory contains hands-on examples demonstrating various caching techniques in Python.

## 🎯 Quick Start

### Run All Examples
```bash
# 1. Simple caching examples
python examples/01-simple-cache/basic_dict_cache.py
python examples/01-simple-cache/lru_cache_demo.py
python examples/01-simple-cache/cache_comparison.py

# 2. Redis examples (requires Docker)
docker-compose up -d
python examples/03-redis-cache/redis_basic.py
```

## 📚 Examples by Module

### 01-simple-cache/ (Beginner)

#### `basic_dict_cache.py`
**What it teaches:**
- Dictionary as a simple cache
- Cache hit vs cache miss
- Performance improvements (1000x+ faster!)
- Manual cache implementation

**Run it:**
```bash
python examples/01-simple-cache/basic_dict_cache.py
```

**Expected output:**
```
Fibonacci(35) without cache: 2.1s
Fibonacci(35) with cache: 0.0001s
Speed improvement: 21,000x faster!
```

**Key takeaways:**
- Caching prevents redundant computations
- Simple dict cache can be very effective
- First call is slow (cache miss), subsequent calls are instant (cache hit)

---

#### `lru_cache_demo.py`
**What it teaches:**
- Python's built-in `@lru_cache` decorator
- Automatic cache management
- Cache statistics with `.cache_info()`
- Cache clearing with `.cache_clear()`
- Size limits and eviction

**Run it:**
```bash
python examples/01-simple-cache/lru_cache_demo.py
```

**Expected output:**
```
Cache Statistics:
  Hits: 15
  Misses: 5
  Size: 5/128
  Hit Rate: 75.0%
```

**Key takeaways:**
- `@lru_cache` is dead simple to use
- Built-in monitoring with cache_info()
- LRU = Least Recently Used eviction policy
- Perfect for function memoization

---

#### `cache_comparison.py`
**What it teaches:**
- Compare different caching strategies
- No cache vs Dict cache vs LRU vs TTL
- When to use each strategy
- Cache hit rates and performance metrics

**Run it:**
```bash
python examples/01-simple-cache/cache_comparison.py
```

**Expected output:**
```
Strategy Comparison:
  No Cache:     0.8s (16 DB queries)
  Dict Cache:   0.3s (5 DB queries)
  LRU Cache:    0.4s (8 DB queries)
  TTL Cache:    0.5s (10 DB queries)
```

**Key takeaways:**
- Different strategies have different trade-offs
- LRU is good for memory-constrained scenarios
- TTL is good for time-sensitive data
- Dict cache is simplest but memory unbounded

---

### 03-redis-cache/ (Intermediate)

#### `redis_basic.py`
**What it teaches:**
- Connecting to Redis
- SET/GET operations
- TTL (time to live) expiration
- JSON object caching
- Cache-aside pattern
- Batch operations
- Hash data structures

**Prerequisites:**
```bash
docker-compose up -d
```

**Run it:**
```bash
python examples/03-redis-cache/redis_basic.py
```

**Expected output:**
```
✅ Connected to Redis!
⚡ CACHE HIT: user:1
💾 CACHE MISS: Querying database for user:2
Cache hit rate: 66.7%
```

**Key takeaways:**
- Redis stores data in-memory (super fast!)
- Built-in TTL for automatic expiration
- Can cache complex objects as JSON
- Survives application restarts
- Can be shared across multiple servers

---

## 🎓 Learning Path

### Absolute Beginner
Start here if you're new to caching:
1. `basic_dict_cache.py` - Learn the fundamentals
2. `lru_cache_demo.py` - See Python's built-in solution
3. Read the lesson: `lessons/module-1/lesson-1.1-what-is-caching.md`

### Intermediate
Once you understand the basics:
1. `cache_comparison.py` - Compare strategies
2. Start Redis: `docker-compose up -d`
3. `redis_basic.py` - Learn distributed caching
4. Read lessons in module-4 about Redis

### Advanced
Ready for production:
1. Build the projects in `projects/`
2. Read module-5 about advanced patterns
3. Implement caching in your own applications

---

## 💡 Tips for Each Example

### Modify and Experiment!

**For `basic_dict_cache.py`:**
- Try different fibonacci numbers: `fib(40)`, `fib(45)`
- Change the expensive computation delay
- Add your own cached function

**For `lru_cache_demo.py`:**
- Change `maxsize` parameter
- Try `@cache` decorator (unlimited size)
- Call `.cache_clear()` and see the difference

**For `cache_comparison.py`:**
- Modify the access pattern
- Change LRU cache size
- Adjust TTL duration
- Add your own caching strategy

**For `redis_basic.py`:**
- Visit Redis Commander: http://localhost:8081
- Change TTL values
- Try different data structures (lists, sets, sorted sets)
- Implement your own cache-aside pattern

---

## 🐛 Troubleshooting

### Import errors
```bash
# Make sure virtual environment is activated
.venv\Scripts\activate

# Install dependencies
uv pip install -e .
```

### Redis connection errors
```bash
# Start Redis
docker-compose up -d

# Check if running
docker ps

# Test connection
docker exec -it caching-redis redis-cli ping
```

### Slow examples
- Some demos include deliberate delays to show caching benefits
- This is intentional! It demonstrates the performance improvement

---

## 📊 Performance Benchmarks

Typical improvements you'll see:

| Example | Without Cache | With Cache | Improvement |
|---------|--------------|------------|-------------|
| Fibonacci(35) | 2000ms | 0.1ms | 20,000x ⚡ |
| Database query | 50ms | 0.1ms | 500x ⚡ |
| API call | 500ms | 0.1ms | 5,000x ⚡ |
| Complex computation | 2000ms | 0.1ms | 20,000x ⚡ |

---

## 🎯 What You'll Learn

### By Module 1 (simple-cache):
- ✅ What caching is and why it matters
- ✅ How to implement a basic cache
- ✅ How to use Python's lru_cache
- ✅ Different caching strategies
- ✅ Measuring cache effectiveness

### By Module 3 (redis-cache):
- ✅ Setting up Redis
- ✅ Basic Redis operations
- ✅ TTL-based expiration
- ✅ Caching complex objects
- ✅ Cache-aside pattern
- ✅ Using Redis data structures

---

## ➡️ Next Steps

After completing these examples:

1. **Read the lessons** in `lessons/` for deeper understanding
2. **Build the projects** in `projects/` for real-world experience
3. **Apply to your code** - find slow operations and cache them!

---

## 📚 Additional Resources

- **Redis Documentation**: https://redis.io/docs/
- **Python functools**: https://docs.python.org/3/library/functools.html
- **Redis Commander**: http://localhost:8081 (after `docker-compose up`)
- **Lessons**: `lessons/module-1/` through `lessons/module-4/`

---

**Happy Caching!** 🚀 Remember: Caching is about trading memory for speed!
