# -----------------------------------------------------------
# Fast index for concept lookup
# Maps words to node IDs for O(1) access
# -----------------------------------------------------------
from knowledge import graph, get_stats

# Build inverted index: word -> node_id
# This allows instant lookup without scanning the entire graph
inverted_index = {}

def build_index():
    """
    Build an inverted index for fast concept lookup.
    Called once at startup to create the index.
    MUST be called after loading or adding new facts.
    """
    inverted_index.clear()
    
    # Index all node names
    for node_name in graph.keys():
        inverted_index[node_name] = node_name
        
        # Also index synonyms/aliases (optional - for future expansion)
        # For example, if "fruit" is indexed, "fruits" can point to "fruit"
    
    return inverted_index


def rebuild_index():
    """
    Rebuild the index after adding new facts.
    This is called automatically when new knowledge is learned.
    """
    build_index()


def lookup_concept(word):
    """
    Fast O(1) lookup: given a word, find its node in the graph.
    Returns the node ID if found, None otherwise.
    """
    return inverted_index.get(word.lower())


def has_concept(word):
    """
    Check if a concept exists in the graph.
    """
    return word.lower() in inverted_index


# Initialize index when module is imported
build_index()

