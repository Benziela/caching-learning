#!/usr/bin/env python3
"""
Basic Dictionary Cache Demo
Shows the simplest form of caching using Python dict
"""
import time


# ============================================================================
# Example 1: Fibonacci WITHOUT Cache (Exponential Time - SLOW!)
# ============================================================================

def fibonacci_slow(n):
    """Calculate fibonacci number recursively - NO CACHE"""
    if n < 2:
        return n
    return fibonacci_slow(n - 1) + fibonacci_slow(n - 2)


# ============================================================================
# Example 2: Fibonacci WITH Cache (Linear Time - FAST!)
# ============================================================================

# Simple dictionary to store results
fibonacci_cache = {}

def fibonacci_cached(n):
    """Calculate fibonacci number recursively - WITH CACHE"""
    # Check if we've already calculated this
    if n in fibonacci_cache:
        return fibonacci_cache[n]  # Return cached result ⚡
    
    # Base case
    if n < 2:
        return n
    
    # Calculate and store in cache
    result = fibonacci_cached(n - 1) + fibonacci_cached(n - 2)
    fibonacci_cache[n] = result
    return result


# ============================================================================
# Example 3: Manual Cache Implementation
# ============================================================================

class SimpleCache:
    """A simple cache implementation using a dictionary"""
    
    def __init__(self):
        self.cache = {}
        self.hits = 0
        self.misses = 0
    
    def get(self, key):
        """Get value from cache"""
        if key in self.cache:
            self.hits += 1
            return self.cache[key]
        else:
            self.misses += 1
            return None
    
    def set(self, key, value):
        """Store value in cache"""
        self.cache[key] = value
    
    def stats(self):
        """Get cache statistics"""
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': f'{hit_rate:.1f}%',
            'size': len(self.cache)
        }


# Create cache instance
cache = SimpleCache()


def expensive_computation(n):
    """Simulate an expensive computation"""
    # Check cache first
    cached_result = cache.get(n)
    if cached_result is not None:
        return cached_result
    
    # Simulate expensive work
    time.sleep(0.1)  # 100ms delay
    result = n ** 2
    
    # Store in cache
    cache.set(n, result)
    return result


# ============================================================================
# Demo Functions
# ============================================================================

def demo_fibonacci():
    """Demonstrate fibonacci with and without cache"""
    print("\n" + "=" * 70)
    print("FIBONACCI DEMO: Cache vs No Cache")
    print("=" * 70)
    
    n = 35
    
    # Without cache
    print(f"\n📊 Computing fibonacci({n}) WITHOUT cache...")
    start = time.time()
    result = fibonacci_slow(n)
    duration_slow = time.time() - start
    print(f"   Result: {result:,}")
    print(f"   Time: {duration_slow:.3f}s")
    
    # With cache
    print(f"\n⚡ Computing fibonacci({n}) WITH cache...")
    start = time.time()
    result = fibonacci_cached(n)
    duration_cached = time.time() - start
    print(f"   Result: {result:,}")
    print(f"   Time: {duration_cached:.6f}s")
    
    # Calculate improvement
    if duration_cached > 0:
        improvement = duration_slow / duration_cached
        print(f"\n🚀 Speed improvement: {improvement:,.0f}x faster!")
    else:
        print(f"\n🚀 Speed improvement: Too fast to measure accurately!")
    print(f"   Without cache: {duration_slow:.3f}s")
    print(f"   With cache:    {duration_cached:.6f}s")


def demo_expensive_computation():
    """Demonstrate caching expensive computations"""
    print("\n" + "=" * 70)
    print("EXPENSIVE COMPUTATION DEMO")
    print("=" * 70)
    
    numbers = [5, 10, 5, 15, 10, 5, 20, 15]
    
    print(f"\nComputing squares for: {numbers}")
    print("\nProcessing:")
    
    for i, num in enumerate(numbers, 1):
        start = time.time()
        result = expensive_computation(num)
        duration = time.time() - start
        
        status = "⚡ CACHE HIT " if duration < 0.05 else "💾 CACHE MISS"
        print(f"  {i}. {num}² = {result:3d}  |  {status}  |  {duration*1000:5.1f}ms")
    
    # Show statistics
    print("\n📊 Cache Statistics:")
    stats = cache.stats()
    for key, value in stats.items():
        print(f"   {key}: {value}")


def demo_cache_benefit():
    """Show cache benefits with multiple calls"""
    print("\n" + "=" * 70)
    print("CACHE BENEFIT DEMONSTRATION")
    print("=" * 70)
    
    print("\n🔄 Making 10 requests for fibonacci(30)...")
    
    # First call (cache miss)
    print("\n1st call (MISS - needs computation):")
    start = time.time()
    result = fibonacci_cached(30)
    first_duration = time.time() - start
    print(f"   Time: {first_duration:.6f}s")
    
    # Subsequent calls (cache hits)
    print("\n2nd-10th calls (HITS - from cache):")
    total_cached_time = 0
    for i in range(9):
        start = time.time()
        result = fibonacci_cached(30)
        duration = time.time() - start
        total_cached_time += duration
    
    avg_cached_time = total_cached_time / 9
    print(f"   Average time: {avg_cached_time:.6f}s")
    
    # Show improvement
    if avg_cached_time > 0:
        print(f"\n⚡ Each cached call is {first_duration/avg_cached_time:.0f}x faster!")
    else:
        print(f"\n⚡ Cached calls are too fast to measure accurately!")
    
    # Calculate total time savings
    time_without_cache = first_duration * 10  # If we computed every time
    time_with_cache = first_duration + total_cached_time
    time_saved = time_without_cache - time_with_cache
    
    print(f"\n💰 Total time for 10 requests:")
    print(f"   Without cache: {time_without_cache:.3f}s")
    print(f"   With cache:    {time_with_cache:.3f}s")
    if time_without_cache > 0:
        print(f"   Time saved:    {time_saved:.3f}s ({time_saved/time_without_cache*100:.0f}%)")
    else:
        print(f"   Time saved:    {time_saved:.3f}s")


# ============================================================================
# Main Demo
# ============================================================================

def main():
    print("\n" + "=" * 70)
    print("🚀 BASIC DICTIONARY CACHE DEMONSTRATION")
    print("=" * 70)
    print("\nThis demo shows the power of caching using simple Python dictionaries.")
    print("Watch how caching transforms slow operations into instant responses!")
    
    try:
        demo_fibonacci()
        demo_expensive_computation()
        demo_cache_benefit()
        
        print("\n" + "=" * 70)
        print("✅ DEMO COMPLETE!")
        print("=" * 70)
        print("\n💡 Key Takeaways:")
        print("   1. Cache stores results to avoid recomputation")
        print("   2. First access is slow (cache miss)")
        print("   3. Subsequent accesses are instant (cache hit)")
        print("   4. Can achieve 1000x+ speed improvements!")
        print("\n📚 Next: Try lru_cache_demo.py to see Python's built-in caching!")
        print("=" * 70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")


if __name__ == "__main__":
    main()
