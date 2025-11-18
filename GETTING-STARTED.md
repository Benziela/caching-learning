# Getting Started with Caching

## 🚀 Quick Start (5 minutes)

### Step 1: Install uv
If you haven't installed uv yet:

```bash
# Windows (PowerShell):
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verify installation:
uv --version
```

### Step 2: Set Up Python Environment
```bash
cd c:\Users\jonathbenjamin_a\Learn\caching-learning

# Create virtual environment and install dependencies
uv venv
.venv\Scripts\activate

# Install project (super fast! ⚡)
uv pip install -e .
```

You should see:
```
Creating virtualenv at: .venv
Resolved X packages in XXms
Installed X packages in XXms
```

### Step 3: Run Your First Cache Example
```bash
python examples/01-simple-cache/basic_dict_cache.py
```

You should see:
```
=== Basic Dictionary Cache Demo ===

Without Cache:
Computing fibonacci(35)... (takes ~2 seconds)
Result: 9227465
Time: 2.1s

With Cache:
Computing fibonacci(35)... (instant!)
Result: 9227465
Time: 0.0001s ⚡

Speed improvement: 21000x faster!
```

### Step 4: Start Redis (Optional - for later lessons)
```bash
docker-compose up -d
```

This starts:
- **Redis** on port 6379
- **Redis Commander** (Web UI) at http://localhost:8081
- **PostgreSQL** on port 5432

Verify Redis is running:
```bash
docker exec -it caching-redis redis-cli ping
# Should return: PONG
```

## 📚 Learning Path

### Beginner (Start Here!)
1. Read **Lesson 1.1**: What is Caching?
2. Run `examples/01-simple-cache/basic_dict_cache.py`
3. Run `examples/01-simple-cache/lru_cache_demo.py`
4. Read **Lesson 2.1**: Dictionary Caching
5. Read **Lesson 2.2**: functools.lru_cache

### Intermediate
1. Complete Beginner path
2. Read **Module 3**: Cache Eviction Strategies
3. Start Redis: `docker-compose up -d`
4. Run `examples/03-redis-cache/redis_basic.py`
5. Read **Module 4**: Redis Caching

### Advanced
1. Complete Intermediate path
2. Read **Module 5**: Advanced Caching Patterns
3. Build **Project 1**: User Profile Cache
4. Build **Project 2**: Product Catalog

## 🎯 Quick Examples

### Example 1: Simple Function Cache
```python
# Without cache - slow
def expensive_function(n):
    import time
    time.sleep(2)  # Simulate expensive operation
    return n * 2

result = expensive_function(5)  # Takes 2 seconds
result = expensive_function(5)  # Takes 2 seconds again!
```

```python
# With cache - fast!
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_function(n):
    import time
    time.sleep(2)
    return n * 2

result = expensive_function(5)  # Takes 2 seconds (first call)
result = expensive_function(5)  # Instant! ⚡ (cached)
```

### Example 2: Redis Cache
```python
import redis

# Connect to Redis
cache = redis.Redis(host='localhost', port=6379)

# Set value with 60 second expiration
cache.setex('user:1', 60, 'John Doe')

# Get value
name = cache.get('user:1')  # b'John Doe'

# After 60 seconds...
name = cache.get('user:1')  # None (expired)
```

### Example 3: API Response Cache
```python
from functools import lru_cache
import requests

@lru_cache(maxsize=100)
def fetch_user(user_id):
    # Expensive API call
    response = requests.get(f'https://api.example.com/users/{user_id}')
    return response.json()

# First call: hits API (slow)
user = fetch_user(1)  

# Subsequent calls: returns cached result (fast!)
user = fetch_user(1)  # Instant! ⚡
```

## 🛠️ Available Commands

### Using Makefile (Recommended)
```bash
make install      # Install dependencies
make dev          # Install with dev tools
make docker-up    # Start Redis & PostgreSQL
make docker-down  # Stop services
make test         # Run tests
make benchmark    # Performance tests
make redis-cli    # Connect to Redis CLI
```

### Manual Commands
```bash
# Activate virtual environment
.venv\Scripts\activate

# Run examples
python examples/01-simple-cache/basic_dict_cache.py
python examples/01-simple-cache/lru_cache_demo.py
python examples/02-custom-cache/ttl_cache.py

# Start services
docker-compose up -d

# Check Redis
docker exec -it caching-redis redis-cli

# Run tests
pytest -v

# Performance benchmarks
pytest --benchmark-only
```

## 📂 Project Structure
```
caching-learning/
├── lessons/
│   ├── module-1/           # Fundamentals
│   │   ├── lesson-1.1-what-is-caching.md
│   │   ├── lesson-1.2-cache-hit-miss.md
│   │   └── lesson-1.3-types-of-caching.md
│   ├── module-2/           # Basic Python caching
│   │   ├── lesson-2.1-dict-cache.md
│   │   └── lesson-2.2-lru-cache.md
│   └── ...
├── examples/
│   ├── 01-simple-cache/    # Start here!
│   │   ├── basic_dict_cache.py
│   │   ├── lru_cache_demo.py
│   │   └── cache_comparison.py
│   ├── 02-custom-cache/
│   │   ├── ttl_cache.py
│   │   └── custom_decorator.py
│   └── ...
└── projects/               # Real-world projects
    ├── user-profile-cache/
    ├── product-catalog/
    └── rate-limiter/
```

## 🎓 What You'll Learn

### Module 1: Why Cache?
```
Database Query: 100ms
API Call: 500ms
Complex Computation: 2000ms

↓ With Caching ↓

Cache Hit: 0.001ms ⚡
Speed improvement: 100,000x - 2,000,000x
```

### Module 2: Python Built-in Caching
```python
# Fibonacci without cache: O(2^n) - exponential!
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

fib(35)  # Takes 2+ seconds

# Fibonacci with cache: O(n) - linear!
@lru_cache
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

fib(35)  # Takes 0.0001 seconds ⚡
```

### Module 3: Cache Strategies
- **LRU**: Remove least recently used (most common)
- **LFU**: Remove least frequently used
- **FIFO**: Remove oldest entry
- **TTL**: Remove after time expires

### Module 4: Redis (Distributed Cache)
- Share cache across multiple servers
- Persist cache data
- Atomic operations
- Pub/Sub for real-time updates

## 🐛 Troubleshooting

### uv not found
```bash
# Reinstall uv
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Add to PATH if needed
echo $env:PATH
```

### Redis connection error
```bash
# Check if Redis is running
docker ps

# If not, start services
docker-compose up -d

# Test connection
docker exec -it caching-redis redis-cli ping
```

### Port already in use (6379 or 5432)
```bash
# Find process using port
netstat -ano | findstr :6379

# Kill process (replace PID)
taskkill /PID <process_id> /F

# Or use different port in docker-compose.yml
```

### Import errors
```bash
# Make sure virtual environment is activated
.venv\Scripts\activate

# Reinstall dependencies
uv pip install -e .
```

## 🎯 Your First Task

### Challenge: Speed Up Fibonacci
1. Open `examples/01-simple-cache/basic_dict_cache.py`
2. Run it and see the performance difference
3. Try changing the input: `fib(40)`, `fib(30)`, `fib(45)`
4. Observe how cache makes it instant!

### Expected Output:
```
Without Cache:
fibonacci(35) = 9227465
Time: 2.1 seconds

With Cache:
fibonacci(35) = 9227465
Time: 0.0001 seconds ⚡

Speed improvement: 21,000x
```

## 📖 Next Steps

1. **Read Lesson 1.1**: `lessons/module-1/lesson-1.1-what-is-caching.md`
2. **Run Examples**: Try all examples in `examples/01-simple-cache/`
3. **Experiment**: Modify examples and see what happens
4. **Build**: Complete the practice exercises in each lesson

## 💡 Pro Tips

1. **Start Simple**: Master dictionary and lru_cache first
2. **Measure**: Always benchmark before and after caching
3. **Invalidate**: Think about when to clear cache
4. **Monitor**: Track cache hit rates in production
5. **Test**: Write tests for cache logic

## 🌟 Real-World Impact

### Netflix
- Caches movie metadata for 100M+ users
- 95% cache hit rate
- Saves millions in database costs

### Twitter
- Caches tweets, timelines, trends
- Serves 500M tweets/day from cache
- Sub-millisecond response times

### Your Applications
- Reduce database load by 90%+
- Speed up API responses 100-1000x
- Lower infrastructure costs
- Improve user experience

---

**Ready to make your applications blazing fast?** Start with the first example! 🚀

```bash
python examples/01-simple-cache/basic_dict_cache.py
```
