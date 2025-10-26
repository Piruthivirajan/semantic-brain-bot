# -----------------------------------------------------------
# Semantic Engine: Handles spreading activation and question answering
# Uses local activation to only explore nearby nodes (brain-inspired)       
# -----------------------------------------------------------
from knowledge import graph, add_fact, save_to_file, get_stats
from indexer import lookup_concept, has_concept, rebuild_index
from nlu import parse_question
import sys


def spread_activation(start_node, depth=2, decay=0.6, threshold=0.15):
    """
    Spreading Activation Algorithm (brain-inspired local activation).
    
    Core technique: Energy spreads from starting node → neighbors → their neighbors
    Mathematical formula: A_new(node) = Σ (A(neighbor) × weight × decay)
    
    Features:
    ✅ Local activation only (not global search)
    ✅ Decay with distance (simulates neural propagation)
    ✅ Threshold filtering (ignores weak activations)
    ✅ Weighted edges (stronger relations spread more)
    
    Args:
        start_node: The starting concept node
        depth: How many hops to explore (default: 2)
        decay: Activation decay factor per hop (default: 0.6)
        threshold: Minimum activation to keep (default: 0.15)
    
    Returns:
        Dictionary mapping node names to their activation strengths
    """
    if not has_concept(start_node):
        return {}
    
    # Relation weights: stronger relations spread more energy
    relation_weights = {
        "is_a": 1.0,           # Strong semantic link
        "grown_in": 0.8,       # Geographic connection
        "has_color": 0.7,      # Property
        "used_in": 0.6,        # Usage relationship
        "category_of": 1.0,    # Strong semantic link
        "has_attribute": 0.5   # Generic attribute
    }
    
    activated = {start_node: 1.0}  # Full activation at start
    frontier = [start_node]
    activation_history = [{start_node: 1.0}]  # Track activation over time

    for hop in range(depth):
        new_frontier = []
        
        for node in frontier:
            if node not in graph:
                continue
            
            current_activation = activated.get(node, 0)
            
            # Only explore connected nodes (LOCAL activation)
            for relation, targets in graph[node].items():
                # Get weight for this relation type
                weight = relation_weights.get(relation, 0.5)
                
                for target in targets:
                    # Calculate new activation using spreading formula
                    # A_new = A_old × weight × decay
                    new_activation = current_activation * weight * decay
                    
                    # Update or add activation
                    existing_activation = activated.get(target, 0)
                    activated[target] = existing_activation + new_activation
                    
                    if target not in [n for frontier_list in activation_history for n in frontier_list]:
                        new_frontier.append(target)
        
        if not new_frontier:
            break
        
        activation_history.append(dict(activated))
        frontier = new_frontier
    
    # Apply threshold filter (ignore weak activations)
    filtered_activated = {
        node: strength for node, strength in activated.items()
        if strength >= threshold
    }
    
    return filtered_activated


def get_answer(concept, relation):
    """
    Retrieve the answer for a given concept and relation.
    
    Args:
        concept: The concept node (e.g., "apple")
        relation: The relation type (e.g., "grown_in")
    
    Returns:
        A formatted answer string
    """
    if not concept or not relation:
        return "I couldn't understand your question."
    
    # Fast lookup using index (O(1) instead of O(N))
    node_id = lookup_concept(concept)
    
    if not node_id:
        return f"I don't have information about '{concept}'."
    
    # Get the activated nodes (local activation)
    activated_nodes = spread_activation(node_id)
    
    # Check if the relation exists for this concept
    if node_id not in graph:
        return f"I don't know anything about '{concept}'."
    
    if relation not in graph[node_id]:
        return f"I don't know the {relation.replace('_', ' ')} of {concept}."
    
    # Extract the answer
    values = graph[node_id][relation]
    
    # Format based on relation type
    if relation == "grown_in":
        return f"{concept.capitalize()} is grown in {', '.join(values)}."
    elif relation == "has_color":
        return f"{concept.capitalize()} is {', '.join(values)} in color."
    elif relation == "is_a":
        return f"{concept.capitalize()} is a {', '.join(values)}."
    else:
        return f"{concept.capitalize()} has {relation}: {', '.join(values)}."


def learn_new_fact(concept, relation, value):
    """
    Learn a new fact and add it to the knowledge graph.
    This is the CORE learning function - makes the system truly dynamic.
    
    Args:
        concept: The concept (e.g., "apple")
        relation: The relation type (e.g., "used_in")
        value: The value (e.g., "pie")
    
    Returns:
        True if successfully learned, False otherwise
    """
    try:
        # Add the fact to the graph
        add_fact(concept, relation, value)
        
        # Rebuild index to include new concept
        rebuild_index()
        
        return True
    except Exception as e:
        print(f"Error learning fact: {e}")
        return False


def parse_learning_command(text):
    """
    Parse a learning command like "Apple used in pie" or "Add: Apple used in pie"
    Only matches EXPLICIT learning patterns (not single words)
    
    Returns:
        (concept, relation, value) if valid, None otherwise
    """
    text_lower = text.lower().strip()
    
    # Skip single words - they're not learning commands
    if ' ' not in text_lower:
        return None
    
    # Remove "add:" prefix if present
    if text_lower.startswith("add:"):
        text_lower = text_lower[4:].strip()
    
    # Check for learning patterns - must have relation words
    concept = None
    value = None
    relation = None
    
    # Pattern 1: "used in" or "used for"
    if " used in " in text_lower or " used for " in text_lower:
        relation = "used_in"
        parts = text_lower.replace(" used in ", "|").replace(" used for ", "|").split("|")
        if len(parts) == 2:
            concept = parts[0].strip()
            value = parts[1].strip()
    
    # Pattern 2: "grown in" or "grows in"  
    elif " grown in " in text_lower or " grows in " in text_lower:
        relation = "grown_in"
        parts = text_lower.replace(" grown in ", "|").replace(" grows in ", "|").split("|")
        if len(parts) == 2:
            concept = parts[0].strip()
            value = parts[1].strip()
    
    # Pattern 3: "color is" or "has color"
    elif " color is " in text_lower or " has color " in text_lower:
        relation = "has_color"
        parts = text_lower.replace(" color is ", "|").replace(" has color ", "|").split("|")
        if len(parts) == 2:
            concept = parts[0].strip()
            value = parts[1].strip()
    
    # Validate: must have all three components
    if concept and value and relation:
        return (concept, relation, value)
    
    return None


def answer(question):
    """
    Main interface for answering questions OR learning new facts.
    
    This is the entry point that:
    1. Detects if user wants to learn or ask
    2. If learning: adds fact to graph
    3. If asking: uses NLU + activation to answer
    4. Returns a formatted response
    
    Args:
        question: The user's input string
    
    Returns:
        A formatted answer
    """
    # Check if this is a learning command
    learned_data = parse_learning_command(question)
    if learned_data:
        concept, relation, value = learned_data
        if learn_new_fact(concept, relation, value):
            return f"✓ Learned: {concept} {relation} {value}"
        else:
            return "❌ Could not learn that fact."
    
    # Otherwise, treat as a question
    concept, relation = parse_question(question)
    
    # Handle single-word queries (no relation detected)
    if concept and not relation:
        # User just typed a concept name - show what we know about it
        return get_concept_info(concept)
    
    # Handle empty or unknown queries
    if not concept:
        return "I couldn't understand your question. Try asking 'What is apple?' or just 'apple' for info."
    
    answer_text = get_answer(concept, relation)
    
    return answer_text


def get_concept_info(concept):
    """
    Get all information about a concept when no specific relation is asked.
    Shows what the system knows about this concept.
    
    Args:
        concept: The concept to get info about
    
    Returns:
        Formatted string with all available information
    """
    if not concept:
        return "I couldn't understand your question."
    
    node_id = lookup_concept(concept)
    if not node_id:
        return f"I don't have information about '{concept}' in my knowledge graph."
    
    if node_id not in graph:
        return f"I don't know anything about '{concept}'."
    
    # Get all relations for this concept
    relations = graph[node_id]
    
    if not relations:
        return f"I know '{concept}' exists, but I don't have detailed information about it."
    
    # Build a summary of all available information
    info_lines = [f"📖 Information about '{concept}':"]
    info_lines.append("=" * 50)
    
    # Track displayed relations to avoid duplicates
    displayed_relations = set()
    
    for relation, values in relations.items():
        # Normalize relation name for display (handle case variations)
        normalized_relation = relation.lower().replace('_', ' ')
        
        # Skip if we've already displayed this normalized relation
        if normalized_relation in displayed_relations:
            continue
        
        displayed_relations.add(normalized_relation)
        
        # Format based on relation type (use normalized comparison)
        if relation.lower() == "is_a":
            info_lines.append(f"  • Type: {', '.join(values)}")
        elif relation.lower() == "grown_in":
            info_lines.append(f"  • Grown in: {', '.join(values)}")
        elif relation.lower() == "has_color":
            info_lines.append(f"  • Color: {', '.join(values)}")
        elif relation.lower() in ["used_in", "used_for"]:
            info_lines.append(f"  • Used in: {', '.join(values)}")
        elif relation.lower() == "created_by":
            info_lines.append(f"  • Created by: {', '.join(values)}")
        elif relation.lower() == "located_in":
            info_lines.append(f"  • Located in: {', '.join(values)}")
        else:
            info_lines.append(f"  • {relation.replace('_', ' ').title()}: {', '.join(values)}")
    
    info_lines.append("")
    info_lines.append(f"💡 You can ask specific questions like:")
    info_lines.append(f"   'Where is {concept} grown?' (if it has a 'grown_in' relation)")
    info_lines.append(f"   'What is {concept}?' (if it has an 'is_a' relation)")
    info_lines.append(f"   Or use: 'viz: {concept}' to see the activation graph!")
    
    return "\n".join(info_lines)


def visualize_activation(concept):
    """
    Visualize the activation pattern when a concept is queried.
    Shows which nodes "light up" like neurons firing.
    
    Args:
        concept: The concept to visualize
    
    Returns:
        Formatted string showing the activation tree
    """
    if not concept:
        return "No concept specified."
    
    node_id = lookup_concept(concept)
    if not node_id:
        return f"Concept '{concept}' not found in knowledge graph."
    
    activated = spread_activation(node_id, depth=2, threshold=0.05)  # Lower threshold for visualization
    
    if not activated:
        return "No nodes activated."
    
    # Sort by activation strength (highest first)
    sorted_nodes = sorted(activated.items(), key=lambda x: x[1], reverse=True)
    
    # Build visualization
    lines = [f"\n🧠 Activation Pattern for '{concept}':"]
    lines.append("=" * 60)
    
    current_strength = None
    for node, strength in sorted_nodes:
        # Group by similar strength
        strength_level = ""
        if strength >= 0.8:
            strength_level = "🔥 HIGH"
        elif strength >= 0.5:
            strength_level = "⚡ MEDIUM"
        elif strength >= 0.2:
            strength_level = "💡 LOW"
        else:
            strength_level = "🌱 TRACE"
        
        lines.append(f"   {strength_level} | {node:20s} | Energy: {strength:.3f}")
    
    lines.append("=" * 60)
    lines.append(f"\n📊 Total nodes activated: {len(activated)}")
    
    return "\n".join(lines)

