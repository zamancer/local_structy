# Day 14: Sets and Dictionaries Integration Mastery

## Objective

Master the combined power of sets and dictionaries by solving complex problems that require both data structures working together. Build expertise in choosing the optimal combination for different scenarios and performance considerations.

## Background

This is your Week 2 capstone day. You'll solve challenging problems that demonstrate mastery of both sets and dictionaries, often using them together in sophisticated ways. These patterns are essential for high-performance applications, data analysis, and system design. The exercises combine real-world complexity with algorithmic efficiency.

## Exercises to Implement

### 1. `deduplicate_records_advanced(records, key_fields, conflict_resolution)`

Deduplicate a list of records using sets for detection and dictionaries for sophisticated conflict resolution.

**Parameters:**

- `records`: List of dictionaries representing data records
- `key_fields`: List of field names that determine uniqueness
- `conflict_resolution`: String describing how to handle conflicts

**Conflict Resolution Strategies:**

- `"keep_first"`: Keep the first occurrence of each unique combination
- `"keep_last"`: Keep the last occurrence
- `"merge_values"`: Merge non-key fields from duplicate records
- `"keep_max_score"`: Keep record with highest score field

**Examples:**

```python
records = [
    {"id": 1, "name": "Alice", "department": "Engineering", "score": 85},
    {"id": 2, "name": "Bob", "department": "Sales", "score": 90},
    {"id": 3, "name": "Alice", "department": "Engineering", "score": 92},  # duplicate by name+dept
    {"id": 4, "name": "Carol", "department": "Marketing", "score": 88}
]

deduplicate_records_advanced(records, ["name", "department"], "keep_max_score")
# {
#     "unique_records": [
#         {"id": 3, "name": "Alice", "department": "Engineering", "score": 92},  # kept higher score
#         {"id": 2, "name": "Bob", "department": "Sales", "score": 90},
#         {"id": 4, "name": "Carol", "department": "Marketing", "score": 88}
#     ],
#     "duplicates_found": 1,
#     "original_count": 4,
#     "final_count": 3,
#     "duplicate_keys": [("Alice", "Engineering")],
#     "resolution_applied": "keep_max_score"
# }
```

### 2. `analyze_data_relationships(dataset)`

Analyze complex relationships in a dataset using sets and dictionaries for pattern detection.

**Parameters:**

- `dataset`: Dictionary containing multiple related data collections

**Returns:**

- Comprehensive relationship analysis using set operations and dictionary aggregations

**Examples:**

```python
dataset = {
    "users": [
        {"user_id": 101, "name": "Alice", "skills": ["Python", "SQL", "React"]},
        {"user_id": 102, "name": "Bob", "skills": ["Java", "Python", "AWS"]},
        {"user_id": 103, "name": "Carol", "skills": ["Python", "React", "Node"]}
    ],
    "projects": [
        {"project_id": 201, "name": "WebApp", "required_skills": ["Python", "React", "SQL"]},
        {"project_id": 202, "name": "API", "required_skills": ["Java", "AWS", "Docker"]},
        {"project_id": 203, "name": "Analytics", "required_skills": ["Python", "SQL", "R"]}
    ]
}

analyze_data_relationships(dataset)
# {
#     "skill_analysis": {
#         "all_skills": {"Python", "SQL", "React", "Java", "AWS", "Node", "Docker", "R"},
#         "user_skills_only": {"Node"},  # skills users have but no projects need
#         "project_skills_only": {"Docker", "R"},  # skills projects need but no users have
#         "common_skills": {"Python", "SQL", "React", "Java", "AWS"},
#         "most_popular_skill": "Python",  # appears in most users/projects
#         "skill_frequency": {"Python": 6, "SQL": 2, "React": 2, ...}
#     },
#     "user_project_matching": {
#         101: {"qualified_projects": [201], "missing_skills_per_project": {202: {"Java", "AWS", "Docker"}, 203: {"R"}}},
#         102: {"qualified_projects": [], "missing_skills_per_project": {201: {"React", "SQL"}, 202: {"Docker"}, 203: {"SQL", "R"}}},
#         103: {"qualified_projects": [], "missing_skills_per_project": {201: {"SQL"}, 202: {"Java", "AWS", "Docker"}, 203: {"SQL", "R"}}}
#     },
#     "project_analysis": {
#         "fully_staffable": [201],  # projects where we have users with all required skills
#         "understaffed": [202, 203],  # projects missing key skills from user base
#         "skill_gaps": {"Docker": 2, "R": 2, "Java": 1}  # skills needed but not available
#     }
# }
```

### 3. `optimize_cache_with_sets(cache_operations, cache_size_limit)`

Implement an advanced cache system using dictionaries for storage and sets for efficient access pattern optimization.

**Parameters:**

- `cache_operations`: List of cache operations with timestamps
- `cache_size_limit`: Maximum number of items in cache

**Returns:**

- Cache performance analysis with optimization recommendations

**Examples:**

```python
cache_operations = [
    ("set", "user:123", {"name": "Alice"}, 1000),
    ("get", "user:123", None, 1005),
    ("set", "user:456", {"name": "Bob"}, 1010),
    ("get", "user:789", None, 1015),  # miss
    ("set", "user:789", {"name": "Carol"}, 1020),
    ("get", "user:123", None, 1025),  # access again
    ("set", "user:111", {"name": "Dave"}, 1030),  # would exceed limit
    ("get", "user:456", None, 1035),  # access after potential eviction
]

optimize_cache_with_sets(cache_operations, 3)
# {
#     "final_cache_state": {
#         "user:123": {"name": "Alice", "last_access": 1025, "access_count": 2},
#         "user:789": {"name": "Carol", "last_access": 1020, "access_count": 0},
#         "user:111": {"name": "Dave", "last_access": 1030, "access_count": 0}
#     },
#     "evicted_keys": {"user:456"},  # evicted to make room
#     "performance_metrics": {
#         "total_operations": 8,
#         "cache_hits": 2,
#         "cache_misses": 2,
#         "hit_rate": 0.5,
#         "evictions": 1
#     },
#     "access_patterns": {
#         "frequently_accessed": {"user:123"},  # accessed multiple times
#         "single_access": {"user:456", "user:789", "user:111"},
#         "never_accessed_after_set": {"user:789", "user:111"}
#     },
#     "optimization_suggestions": [
#         "user:123 is frequently accessed - good cache candidate",
#         "Consider larger cache size to reduce evictions",
#         "user:789 and user:111 set but never accessed - may indicate poor cache strategy"
#     ]
# }
```

### 4. `collaborative_filtering_engine(user_preferences, similarity_threshold)`

Build a recommendation system using sets for preference matching and dictionaries for user similarity scoring.

**Parameters:**

- `user_preferences`: Dictionary mapping users to sets of their preferred items
- `similarity_threshold`: Minimum similarity score to consider users as similar

**Returns:**

- Collaborative filtering recommendations with similarity analysis

**Examples:**

```python
user_preferences = {
    "alice": {"python", "react", "docker", "aws"},
    "bob": {"java", "spring", "docker", "kubernetes"},
    "carol": {"python", "react", "node", "mongodb"},
    "dave": {"python", "django", "postgres", "redis"},
    "eve": {"javascript", "react", "node", "express"}
}

collaborative_filtering_engine(user_preferences, 0.3)
# {
#     "user_similarities": {
#         ("alice", "carol"): 0.5,  # 2 common items / 4 unique items from alice
#         ("alice", "dave"): 0.25,  # 1 common item / 4 unique items from alice
#         ("carol", "eve"): 0.5,    # 2 common items / 4 unique items from carol
#         # ... other pairs above threshold
#     },
#     "similar_users": {
#         "alice": ["carol"],
#         "carol": ["alice", "eve"],
#         "eve": ["carol"],
#         "bob": [],  # no similar users above threshold
#         "dave": []
#     },
#     "recommendations": {
#         "alice": {
#             "recommended_items": {"node", "mongodb"},  # from similar user carol
#             "source_users": ["carol"],
#             "confidence_scores": {"node": 0.5, "mongodb": 0.5}
#         },
#         "carol": {
#             "recommended_items": {"docker", "aws", "express"},  # from alice and eve
#             "source_users": ["alice", "eve"],
#             "confidence_scores": {"docker": 0.5, "aws": 0.5, "express": 0.5}
#         },
#         # ... others
#     },
#     "global_insights": {
#         "most_popular_items": [("python", 3), ("react", 3), ("docker", 2), ("node", 2)],
#         "niche_items": {"spring", "kubernetes", "django", "postgres", "redis", "express"},
#         "user_diversity_scores": {  # how unique each user's preferences are
#             "alice": 0.75,  # 3 out of 4 items shared with others
#             "bob": 0.25,   # only docker shared
#             # ... others
#         }
#     }
# }
```

### 5. `multi_dimensional_grouping(data, grouping_dimensions)`

Group data by multiple criteria using nested dictionaries and sets for efficient organization.

**Parameters:**

- `data`: List of dictionaries representing records to group
- `grouping_dimensions`: List of field names to group by (creates nested structure)

**Returns:**

- Multi-dimensional grouped data with navigation helpers

**Examples:**

```python
data = [
    {"name": "Alice", "department": "Engineering", "level": "Senior", "location": "NYC", "salary": 90000},
    {"name": "Bob", "department": "Engineering", "level": "Junior", "location": "LA", "salary": 70000},
    {"name": "Carol", "department": "Sales", "level": "Senior", "location": "NYC", "salary": 85000},
    {"name": "Dave", "department": "Sales", "level": "Senior", "location": "LA", "salary": 80000},
    {"name": "Eve", "department": "Engineering", "level": "Senior", "location": "NYC", "salary": 95000}
]

multi_dimensional_grouping(data, ["department", "level", "location"])
# {
#     "grouped_data": {
#         "Engineering": {
#             "Senior": {
#                 "NYC": [
#                     {"name": "Alice", "department": "Engineering", "level": "Senior", "location": "NYC", "salary": 90000},
#                     {"name": "Eve", "department": "Engineering", "level": "Senior", "location": "NYC", "salary": 95000}
#                 ]
#             },
#             "Junior": {
#                 "LA": [
#                     {"name": "Bob", "department": "Engineering", "level": "Junior", "location": "LA", "salary": 70000}
#                 ]
#             }
#         },
#         "Sales": {
#             "Senior": {
#                 "NYC": [{"name": "Carol", ...}],
#                 "LA": [{"name": "Dave", ...}]
#             }
#         }
#     },
#     "dimension_analysis": {
#         "departments": {"Engineering", "Sales"},
#         "levels": {"Senior", "Junior"},
#         "locations": {"NYC", "LA"},
#         "combinations_present": {
#             ("Engineering", "Senior", "NYC"): 2,
#             ("Engineering", "Junior", "LA"): 1,
#             ("Sales", "Senior", "NYC"): 1,
#             ("Sales", "Senior", "LA"): 1
#         },
#         "missing_combinations": [
#             ("Engineering", "Junior", "NYC"),
#             ("Engineering", "Senior", "LA"),
#             ("Sales", "Junior", "NYC"),
#             ("Sales", "Junior", "LA")
#         ]
#     },
#     "aggregated_stats": {
#         "Engineering": {"count": 3, "avg_salary": 85000},
#         "Sales": {"count": 2, "avg_salary": 82500},
#         "Senior": {"count": 4, "avg_salary": 87500},
#         "Junior": {"count": 1, "avg_salary": 70000},
#         "NYC": {"count": 3, "avg_salary": 90000},
#         "LA": {"count": 2, "avg_salary": 75000}
#     }
# }
```

### 6. `set_dict_performance_optimizer(operations, optimization_target)`

Analyze and optimize data structure choices between sets, dicts, and their combinations.

**Parameters:**

- `operations`: List of operations to analyze
- `optimization_target`: String - "memory", "speed", "readability"

**Returns:**

- Performance analysis and optimization recommendations

**Examples:**

```python
operations = [
    ("frequent_membership_tests", ["item1", "item2", "item3"], 1000),
    ("count_occurrences", ["a", "b", "a", "c", "b", "a"], 1),
    ("group_by_category", [{"item": "apple", "category": "fruit"}, {"item": "carrot", "category": "vegetable"}], 1),
    ("find_common_elements", [["a", "b", "c"], ["b", "c", "d"]], 100),
    ("maintain_insertion_order", ["first", "second", "third"], 1)
]

set_dict_performance_optimizer(operations, "speed")
# {
#     "operation_analysis": {
#         "frequent_membership_tests": {
#             "recommended_structure": "set",
#             "reasoning": "O(1) average lookup vs O(n) for list",
#             "performance_gain": "1000x for 1000 items",
#             "memory_tradeoff": "Higher memory usage but worth it for frequent access"
#         },
#         "count_occurrences": {
#             "recommended_structure": "Counter (dict subclass)",
#             "reasoning": "Built-in counting functionality, O(1) updates",
#             "alternative": "defaultdict(int) for custom logic"
#         },
#         "group_by_category": {
#             "recommended_structure": "defaultdict(list)",
#             "reasoning": "Automatic list initialization, clean code"
#         },
#         "find_common_elements": {
#             "recommended_structure": "set intersection",
#             "reasoning": "O(min(len(a), len(b))) vs O(len(a) * len(b)) nested loops",
#             "performance_gain": "100x improvement for large datasets"
#         },
#         "maintain_insertion_order": {
#             "recommended_structure": "dict (Python 3.7+) or OrderedDict",
#             "reasoning": "Dicts maintain insertion order since Python 3.7"
#         }
#     },
#     "optimization_summary": {
#         "primary_recommendations": [
#             "Use sets for membership testing",
#             "Use Counter/defaultdict for counting operations",
#             "Use set operations instead of nested loops"
#         ],
#         "performance_impact": {
#             "estimated_speedup": "50-1000x for large datasets",
#             "memory_increase": "10-20% typically acceptable"
#         },
#         "code_complexity": "Generally reduced with proper data structure choice"
#     }
# }
```

### 7. `advanced_data_validation(dataset, validation_rules)`

Implement comprehensive data validation using sets and dictionaries for rule checking and error reporting.

**Parameters:**

- `dataset`: List of dictionaries representing records to validate
- `validation_rules`: Dictionary containing validation specifications

**Returns:**

- Detailed validation report with error categorization

**Examples:**

```python
dataset = [
    {"id": 1, "name": "Alice", "email": "alice@company.com", "age": 25, "department": "Engineering"},
    {"id": 2, "name": "", "email": "invalid-email", "age": -5, "department": "Unknown"},
    {"id": 1, "name": "Bob", "email": "bob@company.com", "age": 30, "department": "Sales"},  # duplicate ID
    {"id": 4, "name": "Carol", "email": "carol@company.com", "department": "Marketing"}  # missing age
]

validation_rules = {
    "required_fields": {"id", "name", "email", "age", "department"},
    "unique_fields": {"id", "email"},
    "valid_departments": {"Engineering", "Sales", "Marketing", "HR"},
    "field_types": {"id": int, "name": str, "email": str, "age": int},
    "field_constraints": {
        "age": lambda x: 0 <= x <= 120,
        "email": lambda x: "@" in x and "." in x,
        "name": lambda x: len(x.strip()) > 0
    }
}

advanced_data_validation(dataset, validation_rules)
# {
#     "validation_summary": {
#         "total_records": 4,
#         "valid_records": 1,
#         "invalid_records": 3,
#         "validation_rate": 0.25
#     },
#     "error_breakdown": {
#         "missing_fields": 1,      # record 4 missing age
#         "duplicate_values": 1,    # duplicate ID 1
#         "invalid_departments": 1, # "Unknown" department
#         "constraint_violations": 2, # empty name, invalid age, bad email
#         "type_errors": 0
#     },
#     "detailed_errors": [
#         {
#             "record_index": 1,
#             "record_id": 2,
#             "errors": {
#                 "name": "Name cannot be empty",
#                 "email": "Invalid email format",
#                 "age": "Age must be between 0 and 120",
#                 "department": "Department 'Unknown' not in valid set"
#             }
#         },
#         {
#             "record_index": 2,
#             "record_id": 1,
#             "errors": {"id": "Duplicate ID found (also in record 0)"}
#         },
#         {
#             "record_index": 3,
#             "record_id": 4,
#             "errors": {"age": "Required field missing"}
#         }
#     ],
#     "field_statistics": {
#         "id": {"unique_values": 3, "duplicates": 1},
#         "name": {"empty_values": 1, "valid_values": 3},
#         "email": {"unique_values": 3, "invalid_formats": 1},
#         "age": {"missing_values": 1, "out_of_range": 1},
#         "department": {"unknown_departments": {"Unknown"}}
#     },
#     "recommendations": [
#         "Implement unique ID generation system",
#         "Add email format validation at input",
#         "Create department master list validation",
#         "Add required field validation before processing"
#     ]
# }
```

### 8. `distributed_system_simulation(nodes, operations, replication_factor)`

Simulate a distributed system using sets and dictionaries to track data consistency and node coordination.

**Parameters:**

- `nodes`: List of node identifiers
- `operations`: List of distributed operations to simulate
- `replication_factor`: Number of nodes that should have each piece of data

**Returns:**

- Distributed system state analysis with consistency checking

**Examples:**

```python
nodes = ["node1", "node2", "node3", "node4", "node5"]
operations = [
    ("write", "key1", "value1", ["node1", "node2", "node3"]),
    ("write", "key2", "value2", ["node2", "node3", "node4"]),
    ("node_failure", "node2", None, None),
    ("read", "key1", None, ["node1", "node3", "node5"]),  # try to read from available nodes
    ("repair", "key1", "value1", ["node4"]),  # repair missing replica
    ("write", "key3", "value3", ["node1", "node4", "node5"])
]

distributed_system_simulation(nodes, operations, 3)
# {
#     "final_state": {
#         "active_nodes": {"node1", "node3", "node4", "node5"},
#         "failed_nodes": {"node2"},
#         "data_distribution": {
#             "key1": {"nodes": {"node1", "node3", "node4"}, "value": "value1", "replicas": 3},
#             "key2": {"nodes": {"node3", "node4"}, "value": "value2", "replicas": 2},  # under-replicated
#             "key3": {"nodes": {"node1", "node4", "node5"}, "value": "value3", "replicas": 3}
#         }
#     },
#     "consistency_analysis": {
#         "properly_replicated": {"key1", "key3"},
#         "under_replicated": {"key2"},  # lost replica due to node2 failure
#         "over_replicated": set(),
#         "inconsistent_data": set(),  # no conflicts detected
#         "unreachable_data": set()    # all data accessible from remaining nodes
#     },
#     "performance_metrics": {
#         "total_operations": 6,
#         "successful_writes": 3,
#         "successful_reads": 1,
#         "node_failures": 1,
#         "repair_operations": 1,
#         "average_replication_factor": 2.67
#     },
#     "health_report": {
#         "system_availability": 0.8,  # 4/5 nodes active
#         "data_durability": 0.67,     # 2/3 keys properly replicated
#         "repair_needed": ["key2"],   # needs additional replica
#         "recommendations": [
#             "Add replica for key2 to meet replication factor",
#             "Consider replacing failed node2",
#             "Monitor node3 and node4 as they hold critical data"
#         ]
#     }
# }
```

## Advanced Integration Patterns

### Sets + Dictionaries for Performance:

```python
# Efficient duplicate detection with metadata
def detect_duplicates_with_context(records, key_field):
    seen = set()
    duplicates = {}
    for i, record in enumerate(records):
        key = record[key_field]
        if key in seen:
            if key not in duplicates:
                duplicates[key] = []
            duplicates[key].append(i)
        else:
            seen.add(key)
    return duplicates

# Fast intersection with count tracking
def intersection_with_frequency(list1, list2):
    freq1 = Counter(list1)
    freq2 = Counter(list2)
    intersection_keys = set(freq1.keys()) & set(freq2.keys())
    return {key: min(freq1[key], freq2[key]) for key in intersection_keys}
```

### Complex Data Structures:

```python
# Graph representation using sets and dicts
def build_graph_adjacency(edges):
    graph = defaultdict(set)
    all_nodes = set()
    for node1, node2 in edges:
        graph[node1].add(node2)
        graph[node2].add(node1)  # undirected
        all_nodes.update([node1, node2])
    return dict(graph), all_nodes

# Multi-index data structure
def create_multi_index(records, index_fields):
    indexes = {field: defaultdict(set) for field in index_fields}
    for i, record in enumerate(records):
        for field in index_fields:
            if field in record:
                indexes[field][record[field]].add(i)
    return indexes
```

## Success Criteria

- Combine sets and dictionaries effectively for complex problem solving
- Choose optimal data structure combinations for different performance requirements
- Implement sophisticated algorithms using both data structures together
- Handle real-world complexity like data validation, caching, and distributed systems
- Demonstrate mastery of advanced patterns like multi-dimensional grouping
- Optimize for different targets (speed, memory, code clarity)

## Practice Tips

1. **Data Structure Selection**: Consider the access patterns needed for your problem
2. **Performance Trade-offs**: Understand when the combination is worth the complexity
3. **Memory Management**: Sets and dicts both use more memory than lists - plan accordingly
4. **Real-world Patterns**: Practice patterns common in system design and data processing
5. **Testing Edge Cases**: Complex combinations create more potential failure points
6. **Code Organization**: Keep combined logic readable with good function decomposition

## Time Goals

- **First attempt**: 35-45 minutes
- **Target speed**: 20-25 minutes
- **Mastery speed**: 12-18 minutes

This completes your Week 2 journey through sets and dictionaries. You should now have mastery-level understanding of both data structures individually and in combination, ready for production-level problem solving.
