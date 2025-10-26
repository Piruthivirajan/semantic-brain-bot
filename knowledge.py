# -----------------------------------------------------------
# Knowledge Graph: Core data structure for storing facts
# This is the "brain" of the system - all facts are stored here
# -----------------------------------------------------------
import json
import os

# Graph structure: node_name -> { relation_name -> [target_nodes] }
# This allows fast local activation without scanning the entire graph
graph = {}


def load_from_file(filepath="training_data.json"):
    """
    Load knowledge graph from a JSON file.
    This allows you to train the system with bulk data.
    """
    global graph
    
    if not os.path.exists(filepath):
        print(f"⚠️ Training data file '{filepath}' not found. Using default example data.")
        _load_default_data()
        return
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            graph = json.load(f)
        print(f"✓ Loaded {len(graph)} concepts from {filepath}")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        _load_default_data()


def _load_default_data():
    """Load default example data if no training file exists."""
    global graph
    graph = {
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
        },
        "orange": {
            "is_a": ["fruit"],
            "grown_in": ["nagpur", "ahmedabad"],
            "has_color": ["orange"]
        },
        "fruit": {
            "category_of": ["apple", "mango", "orange"]
        }
    }
    print("✓ Using default example data")


def add_fact(concept, relation, value):
    """
    Add a fact to the knowledge graph dynamically.
    This is how the system LEARNS new information.
    
    Args:
        concept: The concept node (e.g., "apple")
        relation: The relation type (e.g., "grown_in")
        value: The value for this relation (e.g., "kashmir")
    """
    global graph
    
    if concept not in graph:
        graph[concept] = {}
    
    if relation not in graph[concept]:
        graph[concept][relation] = []
    
    if value not in graph[concept][relation]:
        graph[concept][relation].append(value)


def save_to_file(filepath="training_data.json"):
    """
    Save the current knowledge graph to a file.
    This persists all learned facts.
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(graph, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved {len(graph)} concepts to {filepath}")
    except Exception as e:
        print(f"❌ Error saving data: {e}")


def get_stats():
    """Get statistics about the knowledge graph."""
    total_nodes = len(graph)
    total_relations = sum(len(relations) for relations in graph.values())
    total_facts = sum(len(values) for node in graph.values() for values in node.values())
    
    return {
        "nodes": total_nodes,
        "relations": total_relations,
        "facts": total_facts
    }


# Load data when module is imported
load_from_file()

# After loading, we need to build the index
# This will be done in indexer.py
