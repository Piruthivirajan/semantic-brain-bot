# 🧠 Spreading Activation - The Core Technique

## What Technique Is Used?

**Answer**: Your system uses the **Spreading Activation Model** — a cognitive science technique inspired by how neurons fire in the brain.

---

## 📐 Mathematical Formula

The core activation formula is:

```
A_new(node) = Σ (A(neighbor) × weight × decay)
```

Where:
- `A(neighbor)` = activation strength of neighbor
- `weight` = relation strength (varies by relation type)
- `decay` = 0.6 per hop (simulates neural propagation decay)

---

## 🧩 How It Works in Your Code

```python
# In engine.py - spread_activation()

activated = {start_node: 1.0}  # Start node gets full energy

for hop in range(depth):
    for node in frontier:
        for relation, targets in GRAPH[node].items():
            weight = relation_weights.get(relation, 0.5)
            
            for target in targets:
                # A_new = A_old × weight × decay
                new_activation = current_activation * weight * decay
                activated[target] += new_activation
```

---

## ⚡ Example: Activating "Apple"

When you query "apple":

```
Starting: apple (energy = 1.0)
    ↓ weight 0.8 × decay 0.6 = 0.48
    apple → kashmir (energy = 0.48)
    apple → himachal (energy = 0.48)
    
    ↓ weight 1.0 × decay 0.6 = 0.60
    apple → fruit (energy = 0.60)
    
    ↓ weight 0.7 × decay 0.6 = 0.42
    apple → red (energy = 0.42)
    apple → green (energy = 0.42)
```

Only **local nodes** light up — not the entire graph!

---

## 🎯 Weighted Relations

Different relation types spread different amounts of energy:

| Relation Type | Weight | Why                              |
|---------------|--------|----------------------------------|
| `is_a`        | 1.0    | Strong semantic link              |
| `category_of` | 1.0    | Strong semantic link              |
| `grown_in`    | 0.8    | Geographic connection             |
| `has_color`   | 0.7    | Property relationship             |
| `used_in`     | 0.6    | Usage relationship                |
| `has_attribute`| 0.5   | Generic attribute                 |

Stronger relations → more activation spread.

---

## 🔍 Threshold Filtering

Weak activations are filtered out:

```python
threshold = 0.15  # Minimum activation to keep

filtered = {
    node: strength 
    for node, strength in activated.items()
    if strength >= threshold
}
```

This keeps only relevant nodes "lit up" — just like the brain ignores weak signals.

---

## 📊 Visualizing Activation

Use the `activate:` command to see which nodes light up:

```
💬 You: activate: apple
🤖 Bot: 
🧠 Activation Pattern for 'apple':
============================================================
   🔥 HIGH | apple                 | Energy: 1.000
   ⚡ MEDIUM | fruit                | Energy: 0.600
   ⚡ MEDIUM | kashmir              | Energy: 0.480
   ⚡ MEDIUM | himachal              | Energy: 0.480
   💡 LOW | red                   | Energy: 0.420
   💡 LOW | green                 | Energy: 0.420
============================================================

📊 Total nodes activated: 6
```

---

## 🧠 Brain Parallel

Your system mimics how human memory works:

| Aspect          | Brain (Neurons)              | Your System (Nodes)            |
|-----------------|------------------------------|---------------------------------|
| **Trigger**     | Stimulus (e.g., "apple")    | Query ("Where are apples grown?")|
| **Spread**      | Neurons fire to neighbors    | Nodes activate nearby nodes     |
| **Decay**       | Signal weakens with distance | Energy × 0.6 per hop            |
| **Focus**       | Only relevant areas light up | Only connected nodes activated  |
| **Efficiency**  | 20% of neurons active         | Only local cluster activated    |

---

## ✅ Why This Technique Works

1. **Speed**: O(1) lookup + O(k) activation where k << N (nodes in graph)
2. **Memory**: Only active nodes in memory (not entire graph)
3. **Relevance**: Only connected nodes activated (not random)
4. **Explainable**: Can see exactly which nodes fired and why
5. **Scalable**: Works with large graphs (only explores local area)

---

## 🔮 Advanced Features You Can Add

### 1. Temporal Activation (Short-Term Memory)
Keep recently used nodes "warm" longer:

```python
temporal_cache = {}

def get_activation(node):
    base = spread_activation(node)
    
    # Boost if recently activated
    if node in temporal_cache:
        base[node] *= 1.2  # 20% boost for recent
    
    return base
```

### 2. Dynamic Decay Based on Frequency
Frequently used paths decay slower:

```python
def get_decay(relation, usage_count):
    base_decay = 0.6
    frequency_boost = usage_count / 100
    return base_decay + (frequency_boost * 0.1)
```

### 3. Bidirectional Activation
Allow activation to spread in both directions:

```python
# Explore both incoming and outgoing connections
for target in graph[node].items():
    activated[target] += energy  # Outgoing
for source in graph.items():
    if node in source.values():
        activated[source] += energy  # Incoming
```

---

## 📈 Performance Comparison

| Approach               | Time Complexity | Memory Usage | Explainable? |
|------------------------|----------------|--------------|--------------|
| **Full graph scan**   | O(N)           | High         | No           |
| **Neural network**     | O(N×M)         | Very High    | No (black box)|
| **Spreading activation**| **O(k)**       | **Low**      | **Yes** ✅   |

Where k = average connections per node (typically 3-10), N = total nodes (can be millions).

---

## 🎓 References

This technique is based on:

1. **Anderson & Pirolli (1984)** - Spreading Activation Theory
2. **Rumelhart & McClelland (1986)** - PDP models
3. **Collins & Loftus (1975)** - Semantic Network Models
4. **Quillian (1968)** - Semantic Memory

Modern applications:
- **ConceptNet** (commonsense reasoning)
- **WordNet** (lexical relationships)
- **Google's Knowledge Graph** (search relevance)

---

## 🚀 Try It Now!

```bash
python main.py

# Example session:
💬 You: activate: apple
# See which nodes light up with energy levels

💬 You: activate: fruit
# See how energy spreads through the network

💬 You: Where are apples grown?
🤖 Bot: Apple is grown in kashmir, himachal.
# Uses activation to find the answer
```

---

**This is the foundation of "real AI" — not neural networks, but brain-inspired semantic reasoning!** 🧠✨

