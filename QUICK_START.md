# 🚀 Quick Start Guide

## Step-by-Step: Running Your Semantic Chatbot

---

## 📋 Step 1: Install Python

Make sure you have Python 3.7+ installed.

**Check Python version:**
```bash
python --version
# Should show: Python 3.7 or higher
```

If not installed, download from: https://www.python.org/downloads/

---

## 📦 Step 2: Install Dependencies

Open your terminal/command prompt in the project folder.

### Windows (PowerShell/CMD):
```bash
pip install -r requirements.txt
```

### Mac/Linux:
```bash
pip3 install -r requirements.txt
```

### Install spaCy Language Model:
```bash
python -m spacy download en_core_web_sm
```

**This will install:**
- ✅ spaCy (natural language processing)
- ✅ NetworkX (graph visualization)
- ✅ Matplotlib (plotting)

---

## 🔍 Step 3: Verify Installation

Check that everything installed correctly:

```bash
python -c "import spacy; import networkx; import matplotlib; print('✅ All packages installed!')"
```

You should see: `✅ All packages installed!`

---

## 🎯 Step 4: Run the Chatbot

```bash
python main.py
```

You should see:
```
============================================================
🧠 SEMANTIC CHATBOT - Brain-Inspired Knowledge System
============================================================

📝 Modes:
   1. ASK: Ask questions about stored knowledge
   2. LEARN: Add new facts automatically

📚 Examples:
   - Where are apples grown? (ASK)
   - Add: Apple used in pie (LEARN)
   - What color is a mango? (ASK)
   - Tomato grown in maharashtra (LEARN)

💡 Commands:
   'stats' - Show knowledge graph statistics
   'activate: <concept>' - Show activation levels (text)
   'viz: <concept>' - Draw visual activation graph
   'viz: full' - Draw complete knowledge graph
   'exit' - Save and quit

------------------------------------------------------------
```

---

## 💬 Step 5: Try These Commands

### 5.1. Ask a Question
```bash
💬 You: Where are apples grown?
🤖 Bot: Apple is grown in kashmir, himachal.
```

### 5.2. See Activation Levels (Text)
```bash
💬 You: activate: apple
🤖 Bot: 
🧠 Activation Pattern for 'apple':
============================================================
   🔥 HIGH | apple                 | Energy: 1.000
   ⚡ MEDIUM | fruit                | Energy: 0.600
   ⚡ MEDIUM | kashmir              | Energy: 0.480
   ...
```

### 5.3. Visualize Activation (Graphical)
```bash
💬 You: viz: apple
🤖 Bot: [Opens a window showing the activation graph]
```

You'll see:
- **Gold node**: Starting concept (apple)
- **Orange nodes**: Strong connections
- **Red/Purple nodes**: Weaker connections
- **Gray nodes**: Inactive

### 5.4. Show Statistics
```bash
💬 You: stats
🤖 Bot: 
📊 Knowledge Graph Statistics:
   • Concepts: 15
   • Relations: 30
   • Total Facts: 45
```

### 5.5. Learn New Facts
```bash
💬 You: Apple used in salad
🤖 Bot: ✓ Learned: apple used_in salad
```

### 5.6. See Complete Knowledge Graph
```bash
💬 You: viz: full
🤖 Bot: [Opens window showing entire graph]
```

### 5.7. Exit and Save
```bash
💬 You: exit
🤖 Bot: 
💾 Saved knowledge graph with 46 facts
👋 Goodbye! Keep learning!
```

---

## 🎓 Example Session

Here's a complete example session:

```bash
python main.py

💬 You: stats
🤖 Bot: 
📊 Knowledge Graph Statistics:
   • Concepts: 15
   • Relations: 30
   • Total Facts: 45

💬 You: Where are apples grown?
🤖 Bot: Apple is grown in kashmir, himachal.

💬 You: viz: apple
🤖 Bot: [Opens visualization window - see which nodes light up]

💬 You: What is python?
🤖 Bot: Python is a programming_language.

💬 You: Who created python?
🤖 Bot: Python has created_by: guido_van_rossum.

💬 You: Banana grown in karnataka
🤖 Bot: ✓ Learned: banana grown_in karnataka

💬 You: Where is banana grown?
🤖 Bot: Banana is grown in karnataka.

💬 You: exit
🤖 Bot: 
💾 Saved knowledge graph with 46 facts
👋 Goodbye! Keep learning!
```

---

## 🛠️ Troubleshooting

### Problem 1: "spaCy not installed"
```
⚠️  spaCy not installed. Run: pip install spacy
```

**Solution:**
```bash
pip install spacy
python -m spacy download en_core_web_sm
```

### Problem 2: "spaCy model not found"
```
⚠️  spaCy model not found. Run: python -m spacy download en_core_web_sm
```

**Solution:**
```bash
python -m spacy download en_core_web_sm
```

### Problem 3: "matplotlib not installed"

**Solution:**
```bash
pip install matplotlib networkx
```

### Problem 4: No visualization window appears

**Solution:**
- Make sure you're not running in headless mode
- If using SSH, use X11 forwarding
- Or save to file: `draw_graph_with_activation("apple", "output.png")`

### Problem 5: "I don't have information about..."

This means the concept isn't in your knowledge graph.

**Solution:**
- Add facts: `💬 Add: YourConcept relation value`
- Or edit `training_data.json` directly

---

## 📝 Quick Reference

### Commands:
- `stats` - Show statistics
- `activate: <concept>` - Show text activation
- `viz: <concept>` - Show visual activation graph
- `viz: full` - Show complete knowledge graph
- `exit` - Save and quit

### Question Types:
- `Where is X?` → Location
- `What is X?` → Type/category
- `What color is X?` → Color
- `Who created X?` → Creator
- `What is X used for?` → Usage

### Learning Format:
- `X relation Y` - e.g., "Apple used in salad"
- `Add: X relation Y` - Explicit add command

---

## 🎯 Next Steps

### 1. Explore Different Domains
Try asking about:
- Programming languages
- Geography
- Science
- Movies
- Sports

### 2. Add Your Own Facts
Edit `training_data.json` or use learning commands.

### 3. Experiment with Visualization
```bash
viz: python
viz: mount_everest
viz: albert_einstein
```

### 4. Read the Documentation
- `README.md` - Overview
- `ARCHITECTURE.md` - How it works
- `SPREADING_ACTIVATION.md` - Technical details
- `VISUALIZATION_GUIDE.md` - Visualization guide

---

## ✅ You're Ready!

Your semantic chatbot is now running!

**To start:**
```bash
python main.py
```

**To add more knowledge:**
Edit `training_data.json` or use learning commands.

**To visualize:**
Use `viz:` commands.

**Enjoy your brain-inspired AI system!** 🧠✨

