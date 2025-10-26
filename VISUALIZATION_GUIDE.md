# 🎨 Visualization Guide

## Visual Activation - See the Brain Light Up!

Your semantic chatbot now has **graphical visualization** powered by NetworkX and Matplotlib.

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `spacy` - Natural language processing
- `networkx` - Graph visualization
- `matplotlib` - Plotting and rendering

### 2. Run and Visualize

```bash
python main.py

# Then use these commands:
💬 viz: apple       # See which nodes light up for "apple"
💬 viz: fruit       # See activation for "fruit"
💬 viz: full        # See complete knowledge graph
💬 activate: apple  # Text-based activation levels
```

---

## 🎨 Color Coding

The visualization uses colors to show activation strength:

| Color   | Symbol | Activation Level | Meaning                            |
|---------|--------|------------------|------------------------------------|
| 🟡 Gold | 🔥     | ≥ 0.8            | High activation (start node)       |
| 🟠 Orange| ⚡     | ≥ 0.5            | Medium activation (neighbors)      |
| 🔴 Red   | 💡     | ≥ 0.3            | Low activation (2nd-level)        |
| 🟣 Purple| 🌱     | > 0              | Trace activation (fading)          |
| ⚪ Gray  | ⊘      | 0                | No activation (inactive)          |

---

## 📊 Example: Visualizing "Apple"

### Command
```bash
💬 viz: apple
```

### What You'll See

1. **Graphical Network**
   - Nodes connected by edges (relationships)
   - Starting node: **Apple** (large, gold color)
   - Connected nodes: **fruit, kashmir, red** (orange/red/purple)
   - Gray nodes: inactive (not connected to apple)

2. **Statistics Box**
   ```
   📊 Stats:
      Nodes: 4
      Facts: 12
   ```

3. **Activation Analysis (Text)**
   ```
   🧠 Activation Analysis for 'apple':
   ============================================================
   📊 Statistics:
      • Starting node: apple (1.0)
      • Nodes activated: 6
      • Total energy: 3.42
      • Average activation: 0.570
   
   📈 Activation Levels:
      🔥 HIGH (≥0.8):    apple
      ⚡ MEDIUM (≥0.5):  fruit
      💡 LOW (≥0.3):    kashmir, himachal
      🌱 TRACE (<0.3):  red, green
   ```

---

## 🎯 Commands Explained

### 1. `viz: <concept>` - Visual Activation

Shows which nodes light up when you activate a concept.

**Example:**
```bash
💬 viz: apple
```
- Opens a window showing the graph
- Starting node (apple) is bright gold
- Connected nodes color-coded by activation level
- Gray nodes = inactive

### 2. `viz: full` - Complete Knowledge Graph

Shows the entire knowledge graph structure.

**Example:**
```bash
💬 viz: full
```
- All nodes in blue
- All edges visible
- Great for seeing overall structure

### 3. `activate: <concept>` - Text Activation

Text-based activation report (no graphics).

**Example:**
```bash
💬 activate: apple
```
- Shows activation levels in text
- Lists nodes by activation strength
- Faster than graphical view

---

## 🧠 How It Works

### Spreading Activation Visualization

```
Starting: apple (Energy: 1.0) 🔥 GOLD
    ↓ decay 0.6 × weight 0.8 = 0.48
    └─→ kashmir (Energy: 0.48) ⚡ ORANGE
    └─→ himachal (Energy: 0.48) ⚡ ORANGE
    
    ↓ decay 0.6 × weight 1.0 = 0.60
    └─→ fruit (Energy: 0.60) ⚡ ORANGE
    
    ↓ decay 0.6 × weight 0.7 = 0.42
    └─→ red (Energy: 0.42) 💡 RED
    └─→ green (Energy: 0.42) 💡 RED

Other nodes (mango, orange, etc.) stay gray ⚪
```

The visualization makes this visible!

---

## 📈 Reading the Graph

### Node Size
- **Large nodes** = Higher activation
- **Small nodes** = Lower activation

### Node Color
- **Gold** = Starting point (energy = 1.0)
- **Orange** = Strong connection (energy ≥ 0.5)
- **Red** = Medium connection (energy ≥ 0.3)
- **Purple** = Weak connection (energy < 0.3)
- **Gray** = No activation

### Edges (Lines)
- Show relationships between nodes
- Directed arrows show direction of connection
- Thicker lines = stronger relations

---

## 🎓 Understanding Activation Patterns

### Example 1: Apple

**Visual:**
- Large gold node at center
- Several orange nodes connected (fruit, kashmir, himachal)
- Few red nodes (red, green colors)

**Interpretation:**
- Apple has many strong connections
- Geographic (kashmir) and semantic (fruit) links are strong
- Property links (color) are weaker

### Example 2: Fruit

**Visual:**
- Starting node in gold
- Many colored child nodes (apple, mango, orange)
- Shows category structure

**Interpretation:**
- "Fruit" activates all its instances
- Category-concept relation is strong

---

## 💡 Use Cases

### 1. Understanding Your Knowledge Graph
```bash
💬 viz: full
```
See how well your facts are connected.

### 2. Debugging Queries
```bash
💬 Where are apples grown?
💬 viz: apple
```
See which nodes were activated to answer the question.

### 3. Visual Learning
```bash
💬 Apple used in salad
💬 viz: apple
```
See how new facts integrate into the graph.

### 4. Explaining Answers
```bash
💬 What is an apple?
💬 activate: apple
```
Show users why the system gave that answer.

---

## 🔧 Advanced: Saving Visualizations

Modify `visualizer.py` to save images:

```python
# Save to file instead of showing
draw_graph_with_activation("apple", "activation_apple.png")
```

Example:
```python
from visualizer import draw_graph_with_activation

# Save visualization
draw_graph_with_activation("apple", "output/apple.png")
draw_graph_with_activation("fruit", "output/fruit.png")
```

---

## 🎨 Customization

### Change Colors

Edit `visualizer.py`:

```python
# High activation
color = '#FFD700'  # Change to your color

# Medium activation
color = '#FF8C00'  # Change to your color
```

### Adjust Layout

```python
# In draw_graph_with_activation()
pos = nx.spring_layout(G, k=3, iterations=100)

# k = spacing between nodes
# iterations = layout quality
```

### Change Node Size

```python
if activation >= 0.8:
    size = 3000  # Make larger
```

---

## ✅ Benefits

| Feature                | Benefit                                  |
|------------------------|------------------------------------------|
| **Visual Learning**    | See how knowledge is connected          |
| **Debugging**          | Find why answers are wrong               |
| **Teaching**           | Explain spreading activation             |
| **Exploration**        | Discover hidden connections              |
| **Presentations**       | Show off your AI system                  |

---

## 🎯 Pro Tips

1. **Combine Commands**
   ```bash
   💬 activate: apple
   💬 viz: apple
   ```
   Text + visual gives complete picture

2. **Compare Concepts**
   ```bash
   💬 viz: apple
   💬 viz: mango
   ```
   See differences in connectivity

3. **Show Learning**
   ```bash
   💬 viz: tomato
   💬 Add: Tomato grown in karnataka
   💬 viz: tomato
   ```
   See before/after adding facts

---

## 🚀 Ready to Visualize!

```bash
python main.py

# Try these:
💬 viz: apple
💬 viz: mango
💬 viz: full
💬 activate: fruit
```

**See your brain-inspired AI light up in real-time!** 🧠✨

