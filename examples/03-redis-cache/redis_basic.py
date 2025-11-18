#!/usr/bin/env python3
"""
Redis Cache Basics
Learn Redis caching with practical examples
"""
import redis
import time
import json
from typing import Optional, Any


# ============================================================================
# Redis Connection
# ============================================================================

def get_redis_client():
    """Create Redis connection"""
    try:
        client = redis.Redis(
            host='localhost',
            port=6380,
            db=0,
            decode_responses=True  # Auto-decode bytes to strings
        )
        # Test connection
        client.ping()
        return client
    except redis.ConnectionError:
        print("❌ Error: Cannot connect to Redis!")
        print("   Make sure Redis is running: docker-compose up -d")
        return None


# ============================================================================
# Example 1: Basic Key-Value Cache
# ============================================================================

def demo_basic_cache(r: redis.Redis):
    """Demonstrate basic Redis SET/GET operations"""
    print("\n" + "=" * 70)
    print("DEMO 1: BASIC KEY-VALUE CACHE")
    print("=" * 70)
    
    print("\n1️⃣ Set values:")
    r.set('user:1:name', 'Alice')
    r.set('user:1:email', 'alice@example.com')
    r.set('user:1:age', 30)
    print("   ✅ Stored user:1 data")
    
    print("\n2️⃣ Get values:")
    name = r.get('user:1:name')
    email = r.get('user:1:email')
    age = r.get('user:1:age')
    print(f"   Name: {name}")
    print(f"   Email: {email}")
    print(f"   Age: {age}")
    
    print("\n3️⃣ Check if key exists:")
    exists = r.exists('user:1:name')
    print(f"   user:1:name exists: {bool(exists)}")
    
    print("\n4️⃣ Delete key:")
    r.delete('user:1:age')
    print(f"   Deleted user:1:age")
    age = r.get('user:1:age')
    print(f"   user:1:age value: {age} (None)")


# ============================================================================
# Example 2: TTL (Time To Live)
# ============================================================================

def demo_ttl(r: redis.Redis):
    """Demonstrate time-based expiration"""
    print("\n" + "=" * 70)
    print("DEMO 2: TTL (TIME TO LIVE)")
    print("=" * 70)
    
    print("\n1️⃣ Set value with 3-second TTL:")
    r.setex('session:abc123', 3, 'user_data')
    print("   ✅ session:abc123 expires in 3 seconds")
    
    print("\n2️⃣ Check TTL:")
    ttl = r.ttl('session:abc123')
    print(f"   TTL: {ttl} seconds remaining")
    
    print("\n3️⃣ Get value immediately:")
    value = r.get('session:abc123')
    print(f"   Value: {value}")
    
    print("\n4️⃣ Wait 2 seconds...")
    time.sleep(2)
    ttl = r.ttl('session:abc123')
    print(f"   TTL: {ttl} second remaining")
    
    print("\n5️⃣ Wait 2 more seconds (total 4 seconds)...")
    time.sleep(2)
    value = r.get('session:abc123')
    print(f"   Value: {value} (expired!)")


# ============================================================================
# Example 3: Caching JSON Objects
# ============================================================================

def demo_json_cache(r: redis.Redis):
    """Cache complex objects as JSON"""
    print("\n" + "=" * 70)
    print("DEMO 3: CACHING JSON OBJECTS")
    print("=" * 70)
    
    # Complex user object
    user = {
        'id': 42,
        'name': 'Bob',
        'email': 'bob@example.com',
        'roles': ['admin', 'editor'],
        'settings': {
            'theme': 'dark',
            'notifications': True
        }
    }
    
    print("\n1️⃣ Store complex object:")
    print(f"   Object: {user}")
    r.setex('user:42', 60, json.dumps(user))
    print("   ✅ Stored as JSON (expires in 60s)")
    
    print("\n2️⃣ Retrieve and parse:")
    cached = r.get('user:42')
    user_data = json.loads(cached)
    print(f"   Retrieved: {user_data['name']}")
    print(f"   Roles: {user_data['roles']}")
    print(f"   Theme: {user_data['settings']['theme']}")


# ============================================================================
# Example 4: Cache-Aside Pattern
# ============================================================================

class UserRepository:
    """Simulated user repository with cache-aside pattern"""
    
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.db_queries = 0
        
        # Simulated database
        self.database = {
            1: {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
            2: {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
            3: {'id': 3, 'name': 'Charlie', 'email': 'charlie@example.com'},
        }
    
    def get_user(self, user_id: int) -> Optional[dict]:
        """Get user with cache-aside pattern"""
        cache_key = f'user:{user_id}'
        
        # 1. Try to get from cache
        cached = self.redis.get(cache_key)
        if cached:
            print(f"   ⚡ CACHE HIT: user:{user_id}")
            return json.loads(cached)
        
        # 2. Cache miss - query database
        print(f"   💾 CACHE MISS: Querying database for user:{user_id}")
        self.db_queries += 1
        time.sleep(0.05)  # Simulate DB delay
        
        user = self.database.get(user_id)
        if user is None:
            return None
        
        # 3. Store in cache for future requests
        self.redis.setex(cache_key, 300, json.dumps(user))  # Cache for 5 minutes
        
        return user


def demo_cache_aside(r: redis.Redis):
    """Demonstrate cache-aside pattern"""
    print("\n" + "=" * 70)
    print("DEMO 4: CACHE-ASIDE PATTERN")
    print("=" * 70)
    
    repo = UserRepository(r)
    
    print("\n📋 Requesting users: 1, 2, 1, 3, 1, 2")
    print("-" * 70)
    
    user_ids = [1, 2, 1, 3, 1, 2]
    start = time.time()
    
    for i, user_id in enumerate(user_ids, 1):
        user = repo.get_user(user_id)
        print(f"{i}. {user['name']}")
    
    duration = time.time() - start
    
    print("-" * 70)
    print(f"\n⏱️  Total time: {duration:.3f}s")
    print(f"💾 Database queries: {repo.db_queries}")
    print(f"⚡ Cache hits: {len(user_ids) - repo.db_queries}")
    
    cache_hit_rate = (len(user_ids) - repo.db_queries) / len(user_ids) * 100
    print(f"📊 Cache hit rate: {cache_hit_rate:.1f}%")


# ============================================================================
# Example 5: Multiple Cache Operations
# ============================================================================

def demo_batch_operations(r: redis.Redis):
    """Demonstrate batch operations"""
    print("\n" + "=" * 70)
    print("DEMO 5: BATCH OPERATIONS")
    print("=" * 70)
    
    print("\n1️⃣ Set multiple values at once (MSET):")
    r.mset({
        'product:1:name': 'Laptop',
        'product:1:price': '999.99',
        'product:2:name': 'Mouse',
        'product:2:price': '29.99',
    })
    print("   ✅ Set 4 keys")
    
    print("\n2️⃣ Get multiple values at once (MGET):")
    values = r.mget(['product:1:name', 'product:1:price', 'product:2:name'])
    print(f"   Values: {values}")
    
    print("\n3️⃣ Increment counter:")
    r.set('page_views', 0)
    r.incr('page_views')
    r.incr('page_views')
    r.incr('page_views')
    views = r.get('page_views')
    print(f"   Page views: {views}")


# ============================================================================
# Example 6: Hash Data Structure
# ============================================================================

def demo_hash(r: redis.Redis):
    """Demonstrate Redis hash (like a sub-dictionary)"""
    print("\n" + "=" * 70)
    print("DEMO 6: HASH DATA STRUCTURE")
    print("=" * 70)
    
    print("\n1️⃣ Store user as hash:")
    r.hset('user:100', mapping={
        'name': 'Diana',
        'email': 'diana@example.com',
        'age': '28',
        'city': 'New York'
    })
    print("   ✅ Stored user:100 hash")
    
    print("\n2️⃣ Get single field:")
    name = r.hget('user:100', 'name')
    print(f"   Name: {name}")
    
    print("\n3️⃣ Get all fields:")
    user = r.hgetall('user:100')
    print(f"   Full user: {user}")
    
    print("\n4️⃣ Get multiple fields:")
    values = r.hmget('user:100', ['name', 'city'])
    print(f"   Name and city: {values}")


# ============================================================================
# Main Demo
# ============================================================================

def main():
    print("\n" + "=" * 70)
    print("🚀 REDIS CACHE BASICS")
    print("=" * 70)
    
    # Connect to Redis
    print("\n📡 Connecting to Redis...")
    r = get_redis_client()
    
    if r is None:
        print("\n⚠️  Please start Redis:")
        print("   docker-compose up -d")
        return
    
    print("   ✅ Connected to Redis!")
    
    try:
        # Clean up any existing test data
        r.flushdb()
        
        demo_basic_cache(r)
        demo_ttl(r)
        demo_json_cache(r)
        demo_cache_aside(r)
        demo_batch_operations(r)
        demo_hash(r)
        
        print("\n" + "=" * 70)
        print("✅ ALL DEMOS COMPLETE!")
        print("=" * 70)
        print("\n💡 Key Redis Features:")
        print("   • SET/GET: Store and retrieve values")
        print("   • SETEX: Set with automatic expiration (TTL)")
        print("   • MSET/MGET: Batch operations")
        print("   • HASH: Store objects with multiple fields")
        print("   • INCR: Atomic counter operations")
        print("\n🎯 Redis is perfect for:")
        print("   • Session storage")
        print("   • API response caching")
        print("   • Rate limiting")
        print("   • Leaderboards")
        print("   • Real-time analytics")
        print("\n🔗 Redis Commander UI: http://localhost:8081")
        print("=" * 70 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
    finally:
        r.close()


if __name__ == "__main__":
    main()
