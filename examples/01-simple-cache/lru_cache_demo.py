#!/usr/bin/env python3
"""
LRU Cache Demo using Python's functools.lru_cache
Shows the power of built-in caching decorator
"""
import time
from functools import lru_cache, cache
import sys


# ============================================================================
# Example 1: Simple lru_cache Usage
# ============================================================================

@lru_cache(maxsize=128)
def fibonacci(n):
    """Calculate fibonacci with automatic caching"""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# ============================================================================
# Example 2: Database Simulation with Cache
# ============================================================================

# Simulate database call delays
def simulate_db_query(user_id):
    """Simulate a slow database query"""
    time.sleep(0.1)  # 100ms delay
    return {
        'id': user_id,
        'name': f'User {user_id}',
        'email': f'user{user_id}@example.com'
    }


@lru_cache(maxsize=100)
def get_user_cached(user_id):
    """Get user with caching"""
    return simulate_db_query(user_id)


def get_user_uncached(user_id):
    """Get user without caching"""
    return simulate_db_query(user_id)


# ============================================================================
# Example 3: API Call Simulation
# ============================================================================

@lru_cache(maxsize=50)
def fetch_weather(city):
    """Simulate fetching weather data from external API"""
    time.sleep(0.2)  # 200ms delay
    return {
        'city': city,
        'temp': 72,
        'condition': 'Sunny'
    }


# ============================================================================
# Example 4: Cache with @cache (Python 3.9+) - Unlimited Size
# ============================================================================

if sys.version_info >= (3, 9):
    @cache
    def expensive_calculation(x, y):
        """Expensive calculation with unlimited cache"""
        time.sleep(0.05)
        return x ** y + y ** x
else:
    @lru_cache(maxsize=None)  # Unlimited cache for older Python
    def expensive_calculation(x, y):
        """Expensive calculation with unlimited cache"""
        time.sleep(0.05)
        return x ** y + y ** x


# ============================================================================
# Demo Functions
# ============================================================================

def demo_fibonacci():
    """Demonstrate fibonacci performance"""
    print("\n" + "=" * 70)
    print("DEMO 1: FIBONACCI SEQUENCE")
    print("=" * 70)
    
    numbers = [30, 35, 40, 30, 35, 40]  # Notice duplicates!
    
    print("\nCalculating fibonacci for:", numbers)
    print("\n" + "-" * 70)
    
    for i, n in enumerate(numbers, 1):
        start = time.time()
        result = fibonacci(n)
        duration = time.time() - start
        
        status = "⚡ CACHED" if duration < 0.001 else "💾 COMPUTED"
        print(f"{i}. fib({n:2d}) = {result:12,d}  |  {status}  |  {duration*1000:6.2f}ms")
    
    # Show cache info
    print("\n📊 Cache Statistics:")
    info = fibonacci.cache_info()
    print(f"   Hits: {info.hits}")
    print(f"   Misses: {info.misses}")
    print(f"   Size: {info.currsize}/{info.maxsize}")
    hit_rate = (info.hits / (info.hits + info.misses) * 100) if (info.hits + info.misses) > 0 else 0
    print(f"   Hit Rate: {hit_rate:.1f}%")


def demo_database_cache():
    """Demonstrate database query caching"""
    print("\n" + "=" * 70)
    print("DEMO 2: DATABASE QUERY CACHING")
    print("=" * 70)
    
    user_ids = [1, 2, 3, 1, 2, 3, 4, 1, 2]
    
    print("\n📋 Fetching users:", user_ids)
    
    # Without cache
    print("\n❌ WITHOUT Cache:")
    start = time.time()
    for user_id in user_ids:
        user = get_user_uncached(user_id)
    duration_uncached = time.time() - start
    print(f"   Total time: {duration_uncached:.3f}s")
    print(f"   Avg per request: {duration_uncached/len(user_ids)*1000:.1f}ms")
    
    # With cache
    print("\n✅ WITH Cache:")
    start = time.time()
    for user_id in user_ids:
        user = get_user_cached(user_id)
    duration_cached = time.time() - start
    print(f"   Total time: {duration_cached:.3f}s")
    print(f"   Avg per request: {duration_cached/len(user_ids)*1000:.1f}ms")
    
    # Show improvement
    improvement = duration_uncached / duration_cached
    print(f"\n🚀 Speed improvement: {improvement:.1f}x faster!")
    
    # Show cache stats
    info = get_user_cached.cache_info()
    print(f"\n📊 Cache Stats: {info.hits} hits, {info.misses} misses")


def demo_api_cache():
    """Demonstrate API call caching"""
    print("\n" + "=" * 70)
    print("DEMO 3: API CALL CACHING")
    print("=" * 70)
    
    cities = ['London', 'Paris', 'Tokyo', 'London', 'Paris', 'Tokyo', 'New York']
    
    print("\n🌍 Fetching weather for:", set(cities))
    print("\n" + "-" * 70)
    
    total_time = 0
    for i, city in enumerate(cities, 1):
        start = time.time()
        weather = fetch_weather(city)
        duration = time.time() - start
        total_time += duration
        
        status = "⚡ CACHED" if duration < 0.1 else "💾 API CALL"
        print(f"{i}. {city:10s}  |  {status}  |  {duration*1000:5.1f}ms")
    
    print("-" * 70)
    print(f"Total time: {total_time:.3f}s")
    
    # Show cache info
    info = fetch_weather.cache_info()
    print(f"\n📊 {info.hits} requests served from cache!")
    print(f"   Time saved: ~{info.hits * 0.2:.1f}s")


def demo_cache_clear():
    """Demonstrate clearing cache"""
    print("\n" + "=" * 70)
    print("DEMO 4: CACHE MANAGEMENT")
    print("=" * 70)
    
    print("\n1️⃣ Initial calculation:")
    start = time.time()
    result = expensive_calculation(10, 3)
    duration1 = time.time() - start
    print(f"   expensive_calculation(10, 3) = {result}")
    print(f"   Time: {duration1*1000:.1f}ms")
    
    print("\n2️⃣ Second call (cached):")
    start = time.time()
    result = expensive_calculation(10, 3)
    duration2 = time.time() - start
    print(f"   expensive_calculation(10, 3) = {result}")
    if duration2 > 0:
        print(f"   Time: {duration2*1000:.3f}ms  ⚡ {duration1/duration2:.0f}x faster!")
    else:
        print(f"   Time: {duration2*1000:.3f}ms  ⚡ Extremely fast!")
    
    print("\n3️⃣ Clearing cache...")
    expensive_calculation.cache_clear()
    print("   Cache cleared!")
    
    print("\n4️⃣ After clearing (re-computed):")
    start = time.time()
    result = expensive_calculation(10, 3)
    duration3 = time.time() - start
    print(f"   expensive_calculation(10, 3) = {result}")
    print(f"   Time: {duration3*1000:.1f}ms")


def demo_cache_limits():
    """Demonstrate cache size limits"""
    print("\n" + "=" * 70)
    print("DEMO 5: CACHE SIZE LIMITS")
    print("=" * 70)
    
    # Create a cache with small max size
    @lru_cache(maxsize=3)
    def limited_cache(n):
        time.sleep(0.01)
        return n * 2
    
    print("\nCache maxsize=3, calling with values 1-5:")
    print("-" * 70)
    
    # Fill cache
    for i in range(1, 6):
        start = time.time()
        result = limited_cache(i)
        duration = time.time() - start
        info = limited_cache.cache_info()
        
        status = "⚡ HIT " if duration < 0.005 else "💾 MISS"
        print(f"{i}. limited_cache({i}) = {result}  |  {status}  |  Size: {info.currsize}/3")
    
    print("\n🔄 Calling 1, 2, 3 again (some may be evicted):")
    for i in range(1, 4):
        start = time.time()
        result = limited_cache(i)
        duration = time.time() - start
        info = limited_cache.cache_info()
        
        status = "⚡ HIT " if duration < 0.005 else "💾 MISS (evicted)"
        print(f"   limited_cache({i}) = {result}  |  {status}")
    
    print("\n💡 Lesson: When cache is full, LRU (Least Recently Used) items are evicted!")


# ============================================================================
# Main Demo
# ============================================================================

def main():
    print("\n" + "=" * 70)
    print("🚀 PYTHON LRU_CACHE DEMONSTRATION")
    print("=" * 70)
    print("\nThis demo shows Python's built-in @lru_cache decorator.")
    print("LRU = Least Recently Used (automatic cache management)")
    
    try:
        demo_fibonacci()
        demo_database_cache()
        demo_api_cache()
        demo_cache_clear()
        demo_cache_limits()
        
        print("\n" + "=" * 70)
        print("✅ DEMO COMPLETE!")
        print("=" * 70)
        print("\n💡 Key Features of lru_cache:")
        print("   1. Dead simple: Just add @lru_cache decorator!")
        print("   2. Automatic: Manages cache size and eviction")
        print("   3. Fast: C implementation, highly optimized")
        print("   4. Built-in stats: .cache_info() for monitoring")
        print("   5. Manual control: .cache_clear() when needed")
        print("\n📚 Next: Try cache_comparison.py to see different strategies!")
        print("=" * 70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")


if __name__ == "__main__":
    main()
