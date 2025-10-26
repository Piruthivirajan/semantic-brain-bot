# 🧠 Semantic Bot - Brain-Inspired Knowledge System

A **lightweight, explainable, CPU-friendly** semantic chatbot that works like a mini-brain using **meaning links** instead of neural networks.

---

## 📖 What This Is

**This is NOT a neural AI** (like GPT or BERT).  
**This IS a knowledge-based reasoning engine** that:
- Uses **spaCy** for natural language understanding
- Stores facts in a **graph structure** (nodes + relations)
- Uses **local activation** to only explore nearby nodes (FAST!)
- Answers questions using **stored knowledge**
- Runs on any CPU, no GPU needed

---

## 🎯 Goal

Build a chatbot that:
- ✅ Understands natural language questions
- ✅ Finds concepts quickly (direct index lookup - O(1))
- ✅ Activates only nearby nodes (no global scanning)
- ✅ Answers using stored facts
- ✅ Runs fast on normal CPU (even 4 GB RAM)
- ✅ Is **explainable** (you can see every connection)

---

## 🏗️ Architecture

```
User → [NLU] → [Concept & Relation Extractor]
     → [Indexer] → [Fast Lookup]
     → [Engine] → [Local Activation]
     → [Answer Builder] → Response
```

| Component     | File          | What It Does                                      |
|---------------|---------------|---------------------------------------------------|
| **Knowledge** | `knowledge.py` | Stores the graph: nodes + relations               |
| **Indexer**   | `indexer.py`   | Fast lookup table (word → node) - O(1)            |
| **NLU**       | `nlu.py`       | spaCy-based natural language parsing              |
| **Engine**    | `engine.py`    | Local activation algorithm + answer generation    |
| **Main**      | `main.py`      | Command-line chatbot interface                    |

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Run the Chatbot

```bash
python main.py
```

### 3. Ask Questions

```
💬 You: Where are apples grown?
🤖 Bot: Apple is grown in kashmir, himachal.

💬 You: What color is a mango?
🤖 Bot: Mango is yellow, orange in color.

💬 You: What type is an orange?
🤖 Bot: Orange is a fruit.
```

---

## 🧠 How It Works (Step-by-Step)

### Example Question: "Where are apples grown?"

1. **NLU (`nlu.py`)** - spaCy extracts:
   - Concept: `"apple"`
   - Relation: `"grown_in"`

2. **Indexer (`indexer.py`)** - Fast O(1) lookup:
   ```python
   lookup_concept("apple") → "apple" node
   ```

3. **Engine (`engine.py`)** - Local activation:
   ```
   Starting from "apple" node
   Only activates nearby nodes:
   apple → fruit
   apple → kashmir
   apple → himachal
   apple → red, green
   ```

4. **Answer** - Returns stored fact:
   ```
   "Apple is grown in kashmir, himachal."
   ```

**Key Insight**: It does NOT scan "mango", "dog", "city" - only nearby nodes = **FAST**!

---

## 💡 Why Local Activation?

| Approach              | How It Works                      | Speed     | Memory |
|-----------------------|-----------------------------------|-----------|--------|
| **Global Search**     | Scans entire graph                | Slow      | High   |
| **Local Activation**  | Only explores linked nodes        | **FAST**  | Low    |

This mimics how the brain works: only nearby neurons "light up", not the entire brain!

---

## 📊 Knowledge Graph Structure

```python
{
    "apple": {
        "is_a": ["fruit"],
        "grown_in": ["kashmir", "himachal"],
        "has_color": ["red", "green"],
        "used_in": ["pie", "juice"]
    },
    "mango": {
        "is_a": ["fruit"],
        "grown_in": ["kerala", "maharashtra"],
        "has_color": ["yellow", "orange"]
    }
}
```

**Add your own facts** by editing `knowledge.py`!

---

## 🔮 Future Roadmap

| Stage | Feature                    | Status   |
|-------|----------------------------|----------|
| **1** | Static graph + Q&A         | ✅ Now   |
| **2** | Dynamic learning           | 📅 Next  |
| **3** | Forgetting mechanism       | 📅 Later |
| **4** | Multi-concept reasoning    | 📅 Later |
| **5** | Visual knowledge map       | 📅 Later |
| **6** | Auto-learn from text files | 📅 Later |

---

## 🧪 Testing

Try these questions:
- "Where are apples grown?"
- "What color is a mango?"
- "Where are oranges grown?"
- "What type is an apple?"

---

## 📝 Adding Knowledge

To add more facts, edit `knowledge.py`:

```python
graph = {
    "your_concept": {
        "is_a": ["category"],
        "grown_in": ["location1", "location2"],
        "has_color": ["color1", "color2"]
    }
}
```

Then restart the chatbot!

---

## 🎓 Why Not Neural AI?

| Aspect          | Neural AI (GPT)                     | This Project                      |
|-----------------|-------------------------------------|-----------------------------------|
| Approach        | Statistical patterns                | Explicit knowledge                |
| Explainability  | Black box                           | **See every connection**          |
| Memory          | Needs GPU, large models             | **Runs on 4GB RAM**              |
| Speed           | Slow (requires inference)           | **Instant**                       |
| Accuracy        | May hallucinate                     | **Facts are stored explicitly**   |

---

## 🤝 Contributing

This is a learning project! Feel free to:
- Add more facts to `knowledge.py`
- Improve the NLU in `nlu.py`
- Experiment with activation depth in `engine.py`
- Build Stage 2: Dynamic learning!

---

## 📄 License

MIT License - Feel free to use and modify!

---

**Made with 🧠 for learning about brain-inspired computing**

