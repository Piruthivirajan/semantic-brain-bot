# 🌍 Adding Any Domain to Your Knowledge Graph

## ✅ Yes! You Can Add ANY Topic

Your semantic chatbot is **completely domain-agnostic**. Just add facts, and the system handles everything automatically.

---

## 📋 How It Works

1. **Add facts** → System learns them
2. **Ask questions** → System activates relevant nodes
3. **Get answers** → From your stored facts

The spreading activation algorithm works the **same** regardless of:
- ✅ Domain (science, history, geography, etc.)
- ✅ Language (can add facts in any language)
- ✅ Topic (fruits, programming, countries, etc.)
- ✅ Complexity (simple or complex relations)

---

## 🎯 Adding Different Domains

### Example 1: Programming Languages

```json
{
  "python": {
    "is_a": ["programming_language"],
    "created_by": ["guido_van_rossum"],
    "used_for": ["data_science", "web_development"],
    "has_paradigm": ["object_oriented", "functional"]
  },
  "javascript": {
    "is_a": ["programming_language"],
    "used_for": ["web_development", "mobile_apps"]
  }
}
```

**Questions it can answer:**
- "What is python?"
- "Who created python?"
- "What is python used for?"

---

### Example 2: Geography

```json
{
  "mount_everest": {
    "is_a": ["mountain"],
    "located_in": ["nepal", "china"],
    "height_meters": ["8848"],
    "continent": ["asia"]
  },
  "sahara": {
    "is_a": ["desert"],
    "located_in": ["africa"],
    "size_km2": ["9100000"]
  }
}
```

**Questions it can answer:**
- "Where is Mount Everest?"
- "How tall is Mount Everest?"
- "Where is Sahara?"

---

### Example 3: History

```json
{
  "albert_einstein": {
    "is_a": ["scientist", "physicist"],
    "nationality": ["german", "american"],
    "famous_for": ["theory_of_relativity"],
    "born_in": ["germany"]
  },
  "world_war_2": {
    "is_a": ["war"],
    "years": ["1939", "1945"],
    "involved_countries": ["germany", "france", "uk", "usa"]
  }
}
```

**Questions it can answer:**
- "Who is Albert Einstein?"
- "What is Einstein famous for?"
- "Where was Einstein born?"

---

### Example 4: Movies

```json
{
  "the_matrix": {
    "is_a": ["movie"],
    "directed_by": ["lana_wachowski", "lilly_wachowski"],
    "year": ["1999"],
    "genre": ["sci_fi", "action"]
  },
  "inception": {
    "is_a": ["movie"],
    "directed_by": ["christopher_nolan"],
    "year": ["2010"],
    "genre": ["sci_fi", "thriller"]
  }
}
```

**Questions it can answer:**
- "Who directed The Matrix?"
- "What year was Inception made?"
- "What genre is The Matrix?"

---

## 🚀 How to Add Your Own Domain

### Step 1: Choose Your Concepts

Think about what you want the system to know:

**Example: Sports**
- Concepts: "basketball", "lebron_james", "nba"
- Relations: "plays_for", "team", "position"

### Step 2: Define Relations

Choose relation types that make sense:

```json
{
  "lebron_james": {
    "is_a": ["basketball_player"],
    "plays_for": ["lakers"],
    "position": ["small_forward", "power_forward"],
    "born_in": ["akron_ohio"]
  },
  "nba": {
    "is_a": ["basketball_league"],
    "teams": ["lakers", "warriors", "celtics"]
  }
}
```

### Step 3: Add to `training_data.json`

Just add your facts:

```json
{
  "your_concept": {
    "relation1": ["value1", "value2"],
    "relation2": ["value3"]
  }
}
```

### Step 4: Run and Test!

```bash
python main.py
💬 viz: lebron_james
💬 What team does Lebron play for?
```

---

## 📊 Relation Types You Can Use

You can use **ANY** relation names! Some examples:

| Domain         | Relation Examples                                 |
|----------------|---------------------------------------------------|
| **Geography**  | `located_in`, `borders`, `population`, `capital` |
| **People**     | `works_at`, `born_in`, `awarded`, `married_to`    |
| **Products**   | `made_by`, `price`, `features`, `compatible_with` |
| **Science**    | `discovered_by`, `formula`, `unit`, `experiment` |
| **Business**   | `founded_by`, `industry`, `valuation`, `ceo`     |
| **Education**  | `teaches`, `degree`, `alumni`, `established_in`   |

**The system works with ANY relation names!**

---

## ✅ No Limitations

Your system can handle:

1. **Simple facts**
   ```json
   {"apple": {"color": ["red"]}}
   ```

2. **Multiple values**
   ```json
   {"apple": {"color": ["red", "green", "yellow"]}}
   ```

3. **Multiple relations**
   ```json
   {"python": {"type": ["language"], "paradigm": ["oop"], "year": ["1991"]}}
   ```

4. **Nested concepts**
   ```json
   {"fruit": {"includes": ["apple", "mango"]}}
   ```

5. **Any number of facts**
   ```json
   // Add 10 facts or 10,000 - doesn't matter!
   ```

---

## 🎯 Example: Complete Domain Switch

Let's add **cooking/recipes** domain:

```json
{
  "pasta": {
    "is_a": ["food", "italian_dish"],
    "cooking_time_mins": ["10"],
    "ingredients": ["flour", "egg", "water"],
    "served_with": ["tomato_sauce", "pesto"]
  },
  "chocolate_cake": {
    "is_a": ["dessert"],
    "cooking_time_mins": ["30"],
    "ingredients": ["chocolate", "flour", "sugar", "egg"],
    "temperature_celsius": ["180"]
  }
}
```

**Questions:**
- "What are the ingredients in pasta?"
- "How long to cook chocolate cake?"
- "What is pasta?"

Works perfectly!

---

## 🔍 How NLU Recognizes Your Relations

The system needs to map your relation names to questions. Update `nlu.py` to add new patterns:

```python
# In nlu.py - relation_map
relation_map = {
    "where": "grown_in",
    "located": "located_in",
    "who created": "created_by",
    "directed": "directed_by",
    "ingredients": "has_ingredients",
    # Add your custom mappings!
}
```

For advanced use, add custom relation detection:

```python
def extract_relation(doc):
    # ... existing code ...
    
    # Add domain-specific patterns
    if "ingredients" in doc.text.lower():
        return "has_ingredients"
    if "cooking time" in doc.text.lower():
        return "cooking_time_mins"
    
    # ... rest of code ...
```

---

## 🚀 Testing Your New Domain

### 1. Add Facts

Edit `training_data.json`:

```json
{
  "your_concept": {
    "relation": ["value"]
  }
}
```

### 2. Test Questions

```bash
python main.py

💬 What is your_concept?
💬 activate: your_concept
💬 viz: your_concept
```

### 3. If Questions Don't Work

Check if relation is recognized. Update `nlu.py`:

```python
relation_map = {
    "where": "your_relation",
    "what": "your_other_relation"
}
```

---

## ✅ Summary: You Can Add ANY Topic!

| Question                      | Answer                                    |
|-------------------------------|-------------------------------------------|
| Any domain?                   | ✅ Yes! Just add facts                    |
| Any topic?                    | ✅ Yes! Fruits, cities, people, etc.     |
| Any relation?                 | ✅ Yes! Use any relation names            |
| Any number of facts?          | ✅ Yes! 10 or 10,000                     |
| Any complexity?               | ✅ Yes! Simple or complex                 |
| Any language?                  | ✅ Yes! Add facts in any language         |
| Any structure?                | ✅ Yes! Use any graph structure           |

**The spreading activation algorithm is domain-agnostic!**

---

## 🎓 Pro Tips

### 1. Start Small
Add 5-10 facts first, test, then add more.

### 2. Use Consistent Naming
```json
"grows_in" vs "grown_in"  // Pick one and stick with it
```

### 3. Add Bidirectional Links
```json
{
  "apple": {"is_a": ["fruit"]},
  "fruit": {"includes": ["apple"]}
}
```

### 4. Use Multiple Values
```json
{
  "apple": {"color": ["red", "green", "yellow"]}
}
```

### 5. Save Your Work
```bash
💬 exit  # Automatically saves to training_data.json
```

---

## ✅ Ready to Add Your Domain!

Just add facts to `training_data.json` and the system handles everything automatically! 🚀

