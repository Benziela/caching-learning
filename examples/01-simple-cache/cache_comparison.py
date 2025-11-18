#!/usr/bin/env python3
"""
Cache Strategy Comparison
Compare different caching strategies and their performance
"""
import time
from functools import lru_cache
from typing import Dict, Any


# ============================================================================
# Simulated Database
# ============================================================================

class Database:
    """Simulated database with slow queries"""
    
    def __init__(self):
        self.query_count = 0
        self.data = {
            1: {'id': 1, 'name': 'Alice', 'role': 'Admin'},
            2: {'id': 2, 'name': 'Bob', 'role': 'User'},
            3: {'id': 3, 'name': 'Charlie', 'role': 'User'},
            4: {'id': 4, 'name': 'Diana', 'role': 'Manager'},
            5: {'id': 5, 'name': 'Eve', 'role': 'User'},
        }
    
    def query(self, user_id: int) -> Dict[str, Any]:
        """Simulate slow database query"""
        self.query_count += 1
        time.sleep(0.05)  # 50ms delay
        return self.data.get(user_id)
    
    def reset_stats(self):
        """Reset query counter"""
        self.query_count = 0


# ============================================================================
# Strategy 1: No Cache (Baseline)
# ============================================================================

class NoCacheStrategy:
    """No caching - query database every time"""
    
    def __init__(self, db: Database):
        self.db = db
        self.name = "No Cache"
    
    def get_user(self, user_id: int):
        return self.db.query(user_id)


# ============================================================================
# Strategy 2: Simple Dictionary Cache
# ============================================================================

class DictCacheStrategy:
    """Cache everything in a dictionary (unlimited size)"""
    
    def __init__(self, db: Database):
        self.db = db
        self.cache = {}
        self.hits = 0
        self.misses = 0
        self.name = "Dict Cache"
    
    def get_user(self, user_id: int):
        if user_id in self.cache:
            self.hits += 1
            return self.cache[user_id]
        
        self.misses += 1
        user = self.db.query(user_id)
        self.cache[user_id] = user
        return user
    
    def stats(self):
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': hit_rate,
            'cache_size': len(self.cache)
        }


# ============================================================================
# Strategy 3: LRU Cache (Least Recently Used)
# ============================================================================

class LRUCacheStrategy:
    """LRU cache with size limit"""
    
    def __init__(self, db: Database, maxsize: int = 3):
        self.db = db
        self.maxsize = maxsize
        self.name = f"LRU Cache (size={maxsize})"
        
        # Decorate the method with lru_cache
        @lru_cache(maxsize=maxsize)
        def _get_user(user_id: int):
            return db.query(user_id)
        
        self._get_user = _get_user
    
    def get_user(self, user_id: int):
        return self._get_user(user_id)
    
    def stats(self):
        info = self._get_user.cache_info()
        total = info.hits + info.misses
        hit_rate = (info.hits / total * 100) if total > 0 else 0
        return {
            'hits': info.hits,
            'misses': info.misses,
            'hit_rate': hit_rate,
            'cache_size': info.currsize
        }


# ============================================================================
# Strategy 4: TTL Cache (Time To Live)
# ============================================================================

class TTLCacheStrategy:
    """Cache with time-based expiration"""
    
    def __init__(self, db: Database, ttl: float = 0.2):
        self.db = db
        self.cache = {}
        self.timestamps = {}
        self.ttl = ttl
        self.hits = 0
        self.misses = 0
        self.expirations = 0
        self.name = f"TTL Cache (ttl={ttl}s)"
    
    def get_user(self, user_id: int):
        now = time.time()
        
        # Check if cached and not expired
        if user_id in self.cache:
            age = now - self.timestamps[user_id]
            if age < self.ttl:
                self.hits += 1
                return self.cache[user_id]
            else:
                # Expired
                self.expirations += 1
                del self.cache[user_id]
                del self.timestamps[user_id]
        
        # Cache miss or expired
        self.misses += 1
        user = self.db.query(user_id)
        self.cache[user_id] = user
        self.timestamps[user_id] = now
        return user
    
    def stats(self):
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': hit_rate,
            'cache_size': len(self.cache),
            'expirations': self.expirations
        }


# ============================================================================
# Comparison Test
# ============================================================================

def run_comparison():
    """Compare all caching strategies"""
    
    print("\n" + "=" * 70)
    print("🔬 CACHE STRATEGY COMPARISON")
    print("=" * 70)
    
    # Test pattern: Repeated access with some variety
    access_pattern = [1, 2, 3, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 1, 1]
    
    print(f"\n📋 Access Pattern: {access_pattern}")
    print(f"   Total Requests: {len(access_pattern)}")
    print(f"   Unique Users: {len(set(access_pattern))}")
    
    strategies = [
        NoCacheStrategy(Database()),
        DictCacheStrategy(Database()),
        LRUCacheStrategy(Database(), maxsize=3),
        TTLCacheStrategy(Database(), ttl=0.2),
    ]
    
    print("\n" + "=" * 70)
    
    for strategy in strategies:
        print(f"\n📊 Testing: {strategy.name}")
        print("-" * 70)
        
        db = strategy.db
        db.reset_stats()
        
        start = time.time()
        
        # Execute access pattern
        for user_id in access_pattern:
            user = strategy.get_user(user_id)
        
        duration = time.time() - start
        
        # Print results
        print(f"   Total Time: {duration:.3f}s")
        print(f"   Avg Time/Request: {duration/len(access_pattern)*1000:.1f}ms")
        print(f"   Database Queries: {db.query_count}")
        
        if hasattr(strategy, 'stats'):
            stats = strategy.stats()
            print(f"   Cache Hits: {stats['hits']}")
            print(f"   Cache Misses: {stats['misses']}")
            print(f"   Hit Rate: {stats['hit_rate']:.1f}%")
            print(f"   Cache Size: {stats['cache_size']}")
            if 'expirations' in stats:
                print(f"   Expirations: {stats['expirations']}")


def demo_lru_eviction():
    """Demonstrate LRU cache eviction"""
    
    print("\n" + "=" * 70)
    print("🔄 LRU EVICTION DEMONSTRATION")
    print("=" * 70)
    
    print("\nCache Size = 3, accessing users: 1, 2, 3, 4, 1")
    print("-" * 70)
    
    db = Database()
    strategy = LRUCacheStrategy(db, maxsize=3)
    
    access_sequence = [1, 2, 3, 4, 1]
    
    for i, user_id in enumerate(access_sequence, 1):
        start = time.time()
        user = strategy.get_user(user_id)
        duration = time.time() - start
        
        stats = strategy.stats()
        status = "⚡ HIT " if duration < 0.01 else "💾 MISS"
        
        print(f"{i}. User {user_id}  |  {status}  |  "
              f"Cache: {stats['cache_size']}/3  |  "
              f"Hit Rate: {stats['hit_rate']:.0f}%")
    
    print("\n💡 What Happened:")
    print("   1. Users 1, 2, 3 → Cache fills up")
    print("   2. User 4 → User 1 evicted (least recently used)")
    print("   3. User 1 → Cache miss (was evicted!)")


def demo_ttl_expiration():
    """Demonstrate TTL expiration"""
    
    print("\n" + "=" * 70)
    print("⏰ TTL EXPIRATION DEMONSTRATION")
    print("=" * 70)
    
    print("\nTTL = 0.2s (200ms)")
    print("-" * 70)
    
    db = Database()
    strategy = TTLCacheStrategy(db, ttl=0.2)
    
    print("\n1. Access user 1 (cache miss):")
    user = strategy.get_user(1)
    print(f"   Result: {user['name']}")
    
    print("\n2. Access user 1 again immediately (cache hit):")
    user = strategy.get_user(1)
    print(f"   Result: {user['name']} ⚡")
    
    print("\n3. Wait 250ms...")
    time.sleep(0.25)
    
    print("\n4. Access user 1 after expiration (cache miss):")
    user = strategy.get_user(1)
    print(f"   Result: {user['name']} (expired, re-fetched)")
    
    stats = strategy.stats()
    print(f"\n📊 Stats: {stats['hits']} hits, {stats['misses']} misses, "
          f"{stats['expirations']} expirations")


# ============================================================================
# Main
# ============================================================================

def main():
    print("\n" + "=" * 70)
    print("🚀 CACHE STRATEGY COMPARISON DEMO")
    print("=" * 70)
    print("\nComparing different caching strategies:")
    print("  1. No Cache (baseline)")
    print("  2. Dictionary Cache (unlimited)")
    print("  3. LRU Cache (size-limited)")
    print("  4. TTL Cache (time-limited)")
    
    try:
        run_comparison()
        demo_lru_eviction()
        demo_ttl_expiration()
        
        print("\n" + "=" * 70)
        print("✅ COMPARISON COMPLETE!")
        print("=" * 70)
        print("\n💡 Key Insights:")
        print("   • No Cache: Slowest but always fresh data")
        print("   • Dict Cache: Fastest but memory unlimited")
        print("   • LRU Cache: Good balance of speed and memory")
        print("   • TTL Cache: Best for time-sensitive data")
        print("\n🎯 Choose based on your needs:")
        print("   • Small dataset + fast access → Dict Cache")
        print("   • Large dataset + memory limits → LRU Cache")
        print("   • Data changes over time → TTL Cache")
        print("=" * 70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")


if __name__ == "__main__":
    main()
