# 🏗️ Architecture Overview

## System Flow Diagram

```
┌─────────────┐
│   User      │
│  "Where are │
│ apples grown?"│
└──────┬──────┘
       │
       ▼
┌────────────────────────────────────────────────────────┐
│                  main.py                               │
│         (Command-line interface)                       │
└──────────────┬─────────────────────────────────────────┘
               │
               ▼
┌────────────────────────────────────────────────────────┐
│                    engine.py                           │
│         (Orchestrates the entire flow)                 │
└────────┬───────────────────┬──────────────────────────┘
         │                   │
         ▼                   ▼
┌──────────────────┐  ┌──────────────────┐
│    nlu.py        │  │   indexer.py     │
│                  │  │                  │
│ Uses spaCy to    │  │ Fast O(1) lookup │
│ extract:         │  │ word → node_id   │
│ - concept        │  │                  │
│ - relation       │  └────────┬─────────┘
└────────┬─────────┘           │
         │                     │
         ▼                     ▼
┌────────────────────────────────────────────────────────┐
│              Local Activation Algorithm                │
│  • Start from concept node (e.g., "apple")            │
│  • Only explore linked nodes (kashmir, fruit, etc.)    │
│  • Reduce activation strength with distance           │
│  • NEVER scan entire graph = FAST!                    │
└────────────────────────────────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────────────────────┐
│                   Answer Builder                       │
│  • Format the answer based on relation type           │
│  • Return natural language response                   │
└────────┬──────────────────────────────────────────────┘
         │
         ▼
┌─────────────┐
│   "Apple is │
│grown in     │
│kashmir..."  │
└─────────────┘
```

## Component Details

### 1. knowledge.py - The Knowledge Graph

**Purpose**: Stores all facts in a simple graph structure

**Structure**:
```python
graph = {
    "apple": {
        "is_a": ["fruit"],
        "grown_in": ["kashmir", "himachal"],
        "has_color": ["red", "green"]
    }
}
```

**Key Insight**: Dictionary lookup is O(1) - instant access!

---

### 2. nlu.py - Natural Language Understanding

**Purpose**: Extract concept and relation from questions

**How It Works**:
```python
# Input: "Where are apples grown?"
parse_question(text)
# Output: concept="apple", relation="grown_in"
```

**Uses spaCy** to:
- Find the main noun (concept)
- Detect relation keywords ("where" → "grown_in")

---

### 3. indexer.py - Fast Lookup

**Purpose**: O(1) concept lookup

**How It Works**:
```python
inverted_index = {
    "apple": "apple",
    "mango": "mango",
    ...
}

lookup_concept("apple")  # Returns "apple" in O(1) time
```

**Why Important**: Without indexing, you'd need to scan the entire graph (O(N)). With indexing, it's instant!

---

### 4. engine.py - Semantic Engine

**Purpose**: Core reasoning and answering

**Key Function: `spread_activation()`**
```python
# Starting from "apple" node
activated = spread_activation("apple", depth=2)

# Only explores:
# apple → kashmir
# apple → fruit
# apple → red, green

# Does NOT explore:
# ❌ mango (not connected to apple)
# ❌ dog (not in graph)
# ❌ city (not linked to apple)
```

**Activation Decay**:
- Node at distance 1: activation = 0.6
- Node at distance 2: activation = 0.36
- Mimics how neural activation weakens with distance

---

## Performance Comparison

### Global Search (Traditional Approach)
```python
# ❌ BAD: Scans everything
for node in graph:
    if search_term in node:
        return node
# Time: O(N) - slow!
```

### Local Activation (Our Approach)
```python
# ✅ GOOD: Only explores nearby nodes
lookup_concept(term)  # O(1)
spread_activation(term)  # O(k) where k << N
# Time: O(1 + k) where k = few connected nodes
# Much faster!
```

---

## Memory Footprint

| Component      | Memory Usage | Notes                 |
|----------------|--------------|-----------------------|
| spaCy model    | ~50 MB       | One-time download     |
| Knowledge graph| <1 MB        | Dictionary structure  |
| Index          | <0.1 MB      | Inverted index        |
| **Total**      | **~51 MB**   | Runs on 4GB RAM!      |

---

## Why This Architecture?

### ✅ Advantages

1. **Fast**: Only explores nearby nodes (local activation)
2. **Low Memory**: No neural networks, just graphs
3. **Explainable**: You can see every connection
4. **CPU-Friendly**: No GPU needed
5. **Scalable**: Easy to add new facts

### ❌ What We DON'T Do

1. ❌ Use large neural models (heavy, GPU-based)
2. ❌ Scan entire graph for every query (slow)
3. ❌ Store as text search (not semantic)
4. ❌ Train on random data (we use explicit facts)

---

## Future Enhancements

### Stage 2: Dynamic Learning
```python
# User: "Add: Apple used in pie"
# System automatically adds to graph:
graph["apple"]["used_in"] = ["pie"]
```

### Stage 3: Forgetting Mechanism
```python
# Remove weak/unused connections
# Keep graph small and efficient
```

### Stage 4: Multi-Concept Reasoning
```python
# Question: "Where are apples AND mangoes grown?"
# Answer: "Apples in kashmir, Mangoes in kerala"
```

---

## Design Philosophy

> "Like the brain: only nearby neurons light up, not the entire brain."

This project is:
- 🧠 **Brain-inspired** - Local activation mimics neural networks
- 🔍 **Explainable** - You can see every connection
- ⚡ **Fast** - O(1) lookups + local exploration
- 💾 **Lightweight** - No GPU, runs anywhere
- 🎯 **Goal-oriented** - Designed for specific use cases

---

**Built for learning about brain-inspired computing** 🧠✨

