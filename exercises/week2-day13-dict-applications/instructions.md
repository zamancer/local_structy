# Day 13: Dictionary Applications and Real-World Problems

## Objective

Apply dictionary skills to solve complex, real-world problems. Master nested dictionaries, data analysis patterns, caching strategies, and practical applications that demonstrate when dictionaries are the optimal data structure choice.

## Background

This is your dictionary mastery day. You'll solve problems that mirror real-world scenarios: processing user data, analyzing logs, building caches, managing configurations, and implementing data transformation pipelines. These patterns are essential for backend development, data processing, and system design.

## Exercises to Implement

### 1. `process_user_data(users_list)`

Convert a list of user records into a searchable dictionary structure with multiple access patterns.

**Parameters:**

- `users_list`: List of dictionaries, each representing a user

**Returns:**

- Dictionary with multiple indexes and user statistics

**Examples:**

```python
users = [
    {"id": 101, "name": "Alice", "age": 25, "department": "Engineering", "salary": 75000},
    {"id": 102, "name": "Bob", "age": 30, "department": "Engineering", "salary": 80000},
    {"id": 103, "name": "Carol", "age": 28, "department": "Sales", "salary": 60000},
    {"id": 104, "name": "Dave", "age": 35, "department": "Sales", "salary": 65000}
]

process_user_data(users)
# {
#     "by_id": {101: {...}, 102: {...}, 103: {...}, 104: {...}},
#     "by_department": {
#         "Engineering": [{"id": 101, ...}, {"id": 102, ...}],
#         "Sales": [{"id": 103, ...}, {"id": 104, ...}]
#     },
#     "by_age_group": {
#         "20-30": [{"id": 101, ...}, {"id": 103, ...}],
#         "30-40": [{"id": 102, ...}, {"id": 104, ...}]
#     },
#     "stats": {
#         "total_users": 4,
#         "departments": ["Engineering", "Sales"],
#         "avg_age": 29.5,
#         "avg_salary": 70000.0,
#         "salary_by_dept": {"Engineering": 77500.0, "Sales": 62500.0}
#     }
# }
```

### 2. `log_analyzer(log_entries)`

Analyze system log entries to extract patterns, frequencies, and insights.

**Parameters:**

- `log_entries`: List of log entry dictionaries

**Returns:**

- Comprehensive log analysis report

**Examples:**

```python
logs = [
    {"timestamp": "2024-01-15 10:00:01", "level": "INFO", "service": "api", "message": "Request processed"},
    {"timestamp": "2024-01-15 10:00:05", "level": "ERROR", "service": "api", "message": "Database timeout"},
    {"timestamp": "2024-01-15 10:00:10", "level": "INFO", "service": "web", "message": "Page loaded"},
    {"timestamp": "2024-01-15 10:00:15", "level": "ERROR", "service": "api", "message": "Database timeout"},
    {"timestamp": "2024-01-15 10:00:20", "level": "WARN", "service": "cache", "message": "Cache miss"}
]

log_analyzer(logs)
# {
#     "summary": {
#         "total_entries": 5,
#         "time_range": "2024-01-15 10:00:01 to 2024-01-15 10:00:20",
#         "duration_seconds": 19
#     },
#     "by_level": {
#         "INFO": 2, "ERROR": 2, "WARN": 1
#     },
#     "by_service": {
#         "api": 3, "web": 1, "cache": 1
#     },
#     "error_analysis": {
#         "total_errors": 2,
#         "error_rate": 0.4,
#         "most_common_error": "Database timeout",
#         "services_with_errors": ["api"]
#     },
#     "patterns": {
#         "repeated_messages": {"Database timeout": 2},
#         "service_error_rates": {"api": 0.67, "web": 0.0, "cache": 0.0}
#     }
# }
```

### 3. `build_cache_system(operations)`

Implement a simple cache system that tracks hits, misses, and evictions.

**Parameters:**

- `operations`: List of cache operations (get/set/delete)

**Returns:**

- Dictionary with cache state and operation statistics

**Examples:**

```python
operations = [
    ("set", "user:123", {"name": "Alice", "age": 25}),
    ("set", "user:456", {"name": "Bob", "age": 30}),
    ("get", "user:123"),
    ("get", "user:789"),  # miss
    ("set", "user:789", {"name": "Carol", "age": 28}),
    ("delete", "user:456"),
    ("get", "user:456"),  # miss after deletion
]

build_cache_system(operations)
# {
#     "cache_contents": {
#         "user:123": {"name": "Alice", "age": 25},
#         "user:789": {"name": "Carol", "age": 28}
#     },
#     "statistics": {
#         "total_operations": 7,
#         "sets": 3,
#         "gets": 3,
#         "deletes": 1,
#         "cache_hits": 1,
#         "cache_misses": 2,
#         "hit_rate": 0.33,
#         "current_size": 2
#     },
#     "operation_log": [
#         {"op": "set", "key": "user:123", "result": "stored"},
#         {"op": "get", "key": "user:123", "result": "hit"},
#         {"op": "get", "key": "user:789", "result": "miss"},
#         # ... etc
#     ]
# }
```

### 4. `configuration_manager(config_updates, base_config)`

Manage hierarchical configuration with inheritance, overrides, and validation.

**Parameters:**

- `config_updates`: List of configuration changes to apply
- `base_config`: Base configuration dictionary

**Returns:**

- Final configuration with change history and validation results

**Examples:**

```python
base_config = {
    "database": {"host": "localhost", "port": 5432, "timeout": 30},
    "cache": {"ttl": 300, "max_size": 1000},
    "features": {"logging": True, "metrics": False}
}

config_updates = [
    ("set", "database.host", "prod-db.example.com"),
    ("set", "cache.ttl", 600),
    ("set", "features.new_feature", True),
    ("delete", "features.metrics")
]

configuration_manager(config_updates, base_config)
# {
#     "final_config": {
#         "database": {"host": "prod-db.example.com", "port": 5432, "timeout": 30},
#         "cache": {"ttl": 600, "max_size": 1000},
#         "features": {"logging": True, "new_feature": True}
#     },
#     "changes_applied": [
#         {"operation": "set", "path": "database.host", "old_value": "localhost", "new_value": "prod-db.example.com"},
#         {"operation": "set", "path": "cache.ttl", "old_value": 300, "new_value": 600},
#         {"operation": "set", "path": "features.new_feature", "old_value": None, "new_value": True},
#         {"operation": "delete", "path": "features.metrics", "old_value": False}
#     ],
#     "config_stats": {
#         "total_settings": 6,
#         "sections": 3,
#         "changes_made": 4
#     }
# }
```

### 5. `inventory_management(transactions, initial_inventory)`

Track inventory changes, calculate totals, and identify low-stock items.

**Parameters:**

- `transactions`: List of inventory transactions (purchase/sale/adjustment)
- `initial_inventory`: Starting inventory levels

**Returns:**

- Current inventory state with transaction history and alerts

**Examples:**

```python
initial_inventory = {
    "laptop": {"quantity": 50, "price": 999.99, "min_stock": 10},
    "mouse": {"quantity": 200, "price": 25.99, "min_stock": 50},
    "keyboard": {"quantity": 75, "price": 79.99, "min_stock": 20}
}

transactions = [
    {"type": "sale", "item": "laptop", "quantity": 15, "timestamp": "2024-01-15 09:00"},
    {"type": "purchase", "item": "mouse", "quantity": 100, "timestamp": "2024-01-15 10:00"},
    {"type": "sale", "item": "laptop", "quantity": 30, "timestamp": "2024-01-15 11:00"},
    {"type": "adjustment", "item": "keyboard", "quantity": -5, "reason": "damaged", "timestamp": "2024-01-15 12:00"}
]

inventory_management(transactions, initial_inventory)
# {
#     "current_inventory": {
#         "laptop": {"quantity": 5, "price": 999.99, "min_stock": 10},
#         "mouse": {"quantity": 300, "price": 25.99, "min_stock": 50},
#         "keyboard": {"quantity": 70, "price": 79.99, "min_stock": 20}
#     },
#     "alerts": {
#         "low_stock": ["laptop"],  # quantity (5) < min_stock (10)
#         "out_of_stock": []
#     },
#     "transaction_summary": {
#         "total_transactions": 4,
#         "sales": {"count": 2, "total_quantity": 45},
#         "purchases": {"count": 1, "total_quantity": 100},
#         "adjustments": {"count": 1, "total_quantity": -5}
#     },
#     "value_analysis": {
#         "total_inventory_value": 28694.25,
#         "most_valuable_item": "laptop",
#         "least_valuable_item": "mouse"
#     }
# }
```

### 6. `social_network_analyzer(connections, user_profiles)`

Analyze social network data to find influence patterns and connection statistics.

**Parameters:**

- `connections`: List of user connection pairs
- `user_profiles`: Dictionary of user profile information

**Returns:**

- Social network analysis with influence metrics and community insights

**Examples:**

```python
connections = [
    ("alice", "bob"), ("alice", "carol"), ("bob", "dave"),
    ("carol", "dave"), ("carol", "eve"), ("dave", "frank"),
    ("eve", "frank"), ("frank", "alice")
]

user_profiles = {
    "alice": {"age": 25, "location": "NYC", "interests": ["tech", "music"]},
    "bob": {"age": 30, "location": "LA", "interests": ["tech", "sports"]},
    "carol": {"age": 28, "location": "NYC", "interests": ["art", "music"]},
    "dave": {"age": 35, "location": "Chicago", "interests": ["sports", "food"]},
    "eve": {"age": 22, "location": "NYC", "interests": ["art", "tech"]},
    "frank": {"age": 40, "location": "Seattle", "interests": ["music", "food"]}
}

social_network_analyzer(connections, user_profiles)
# {
#     "network_stats": {
#         "total_users": 6,
#         "total_connections": 8,
#         "average_connections": 2.67
#     },
#     "user_metrics": {
#         "alice": {"connections": 3, "influence_score": 0.5},
#         "bob": {"connections": 2, "influence_score": 0.33},
#         # ... etc for all users
#     },
#     "most_connected": ["alice"],  # 3 connections
#     "communities": {
#         "NYC": ["alice", "carol", "eve"],
#         "LA": ["bob"],
#         "Chicago": ["dave"],
#         "Seattle": ["frank"]
#     },
#     "interest_analysis": {
#         "tech": 3, "music": 3, "art": 2, "sports": 2, "food": 2
#     }
# }
```

### 7. `data_transformation_pipeline(raw_data, transformations)`

Apply a series of data transformations to clean and process raw data.

**Parameters:**

- `raw_data`: List of dictionaries representing raw records
- `transformations`: List of transformation specifications

**Returns:**

- Transformed data with processing statistics and quality metrics

**Examples:**

```python
raw_data = [
    {"name": "  Alice Smith  ", "age": "25", "email": "ALICE@EXAMPLE.COM", "score": "85.5"},
    {"name": "Bob Jones", "age": "invalid", "email": "bob@test", "score": "92.0"},
    {"name": "", "age": "30", "email": "carol@example.com", "score": "78.3"}
]

transformations = [
    {"field": "name", "operation": "strip_and_title"},
    {"field": "age", "operation": "to_int_or_none"},
    {"field": "email", "operation": "lowercase_and_validate"},
    {"field": "score", "operation": "to_float"},
    {"operation": "remove_invalid_records"}
]

data_transformation_pipeline(raw_data, transformations)
# {
#     "transformed_data": [
#         {"name": "Alice Smith", "age": 25, "email": "alice@example.com", "score": 85.5, "valid": True},
#         {"name": "Carol", "age": 30, "email": "carol@example.com", "score": 78.3, "valid": True}
#     ],
#     "processing_stats": {
#         "input_records": 3,
#         "output_records": 2,
#         "records_dropped": 1,
#         "drop_rate": 0.33
#     },
#     "field_quality": {
#         "name": {"valid": 2, "invalid": 1, "quality_score": 0.67},
#         "age": {"valid": 2, "invalid": 1, "quality_score": 0.67},
#         "email": {"valid": 2, "invalid": 1, "quality_score": 0.67},
#         "score": {"valid": 3, "invalid": 0, "quality_score": 1.0}
#     },
#     "transformations_applied": [
#         "strip_and_title on name field",
#         "to_int_or_none on age field",
#         "lowercase_and_validate on email field",
#         "to_float on score field",
#         "removed 1 invalid records"
#     ]
# }
```

### 8. `performance_monitoring_dashboard(metrics_data)`

Create a performance monitoring dashboard from system metrics data.

**Parameters:**

- `metrics_data`: List of metric readings with timestamps

**Returns:**

- Dashboard data with trends, alerts, and performance insights

**Examples:**

```python
metrics_data = [
    {"timestamp": "2024-01-15 10:00:00", "cpu_usage": 45.2, "memory_usage": 78.5, "response_time": 120},
    {"timestamp": "2024-01-15 10:01:00", "cpu_usage": 52.1, "memory_usage": 82.1, "response_time": 135},
    {"timestamp": "2024-01-15 10:02:00", "cpu_usage": 48.7, "memory_usage": 79.8, "response_time": 128},
    {"timestamp": "2024-01-15 10:03:00", "cpu_usage": 89.3, "memory_usage": 91.2, "response_time": 250},
    {"timestamp": "2024-01-15 10:04:00", "cpu_usage": 42.1, "memory_usage": 75.6, "response_time": 115}
]

performance_monitoring_dashboard(metrics_data)
# {
#     "current_status": {
#         "cpu_usage": 42.1,
#         "memory_usage": 75.6,
#         "response_time": 115,
#         "status": "healthy"  # based on thresholds
#     },
#     "trends": {
#         "cpu_usage": {"avg": 55.48, "max": 89.3, "min": 42.1, "trend": "stable"},
#         "memory_usage": {"avg": 81.44, "max": 91.2, "min": 75.6, "trend": "stable"},
#         "response_time": {"avg": 149.6, "max": 250, "min": 115, "trend": "improving"}
#     },
#     "alerts": [
#         {"timestamp": "2024-01-15 10:03:00", "metric": "cpu_usage", "value": 89.3, "threshold": 80, "severity": "warning"},
#         {"timestamp": "2024-01-15 10:03:00", "metric": "memory_usage", "value": 91.2, "threshold": 90, "severity": "warning"}
#     ],
#     "recommendations": [
#         "CPU usage spiked to 89.3% at 10:03:00 - investigate processes",
#         "Memory usage approaching 91.2% - consider scaling",
#         "Response times improved in recent readings"
#     ]
# }
```

## Real-World Applications Reference

### Data Processing Patterns:

```python
# ETL Pipeline Pattern
def extract_transform_load(raw_data):
    extracted = extract_from_source(raw_data)
    transformed = apply_business_rules(extracted)
    loaded = load_to_destination(transformed)
    return loaded

# Aggregation Pattern
def aggregate_by_groups(data, group_key, agg_functions):
    groups = {}
    for item in data:
        key = item[group_key]
        if key not in groups:
            groups[key] = []
        groups[key].append(item)

    return {
        group: {func.__name__: func([item[field] for item in items])
                for func in agg_functions}
        for group, items in groups.items()
    }
```

### Caching and Memoization:

```python
# LRU Cache Pattern
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)  # Mark as recently used
            return self.cache[key]
        return None

    def set(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        elif len(self.cache) >= self.capacity:
            self.cache.popitem(last=False)  # Remove least recent
        self.cache[key] = value
```

### Configuration Management:

```python
# Nested dictionary access
def get_nested_value(config, path, default=None):
    keys = path.split('.')
    current = config
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

def set_nested_value(config, path, value):
    keys = path.split('.')
    current = config
    for key in keys[:-1]:
        if key not in current:
            current[key] = {}
        current = current[key]
    current[keys[-1]] = value
```

## Success Criteria

- Solve complex data processing problems using dictionaries as the primary tool
- Implement hierarchical data structures and nested dictionary access patterns
- Build systems that track state changes and maintain audit trails
- Analyze data patterns and generate insights from dictionary-based data
- Apply caching, configuration management, and monitoring patterns
- Handle data validation and transformation pipelines

## Practice Tips

1. **Structure First**: Plan your dictionary structure before implementing logic
2. **Nested Access**: Master safe nested dictionary access with get() and defaults
3. **State Tracking**: Use dictionaries to maintain application state and history
4. **Data Validation**: Always validate input data before processing
5. **Performance**: Consider memory usage for large datasets
6. **Real Scenarios**: Think about how these patterns apply to web applications, APIs, and data processing

## Time Goals

- **First attempt**: 30-35 minutes
- **Target speed**: 15-18 minutes
- **Mastery speed**: 8-12 minutes
