# -----------------------------------------------------------
# Visualizer: Show knowledge graph and activation patterns
# Uses NetworkX to draw graph, matplotlib to show activation
# -----------------------------------------------------------
try:
    import matplotlib.pyplot as plt
    import networkx as nx
    import matplotlib.patches as mpatches
except ImportError:
    print("⚠️  matplotlib/networkx not installed. Run: pip install networkx matplotlib")
    exit(1)

from knowledge import graph, get_stats
from engine import spread_activation
from indexer import lookup_concept


def draw_graph_with_activation(concept, output_file=None):
    """
    Visualize the knowledge graph with activation patterns.
    Shows which nodes "light up" based on activation strength.
    
    Args:
        concept: The concept to visualize activation for
        output_file: Optional file to save the visualization
    """
    # Create directed graph
    G = nx.DiGraph()
    
    # Add all nodes and edges from knowledge graph
    for source, relations in graph.items():
        for relation, targets in relations.items():
            for target in targets:
                G.add_edge(source, target, relation=relation)
    
    # Get activation pattern
    activated = {}
    if concept:
        node_id = lookup_concept(concept)
        if node_id:
            activated = spread_activation(node_id, depth=2, threshold=0.05)
    
    # Setup figure
    plt.figure(figsize=(16, 12))
    plt.title(f'🧠 Knowledge Graph Activation: "{concept}"\n' +
              f'(Yellow = High Activation 🔥, Red = Medium ⚡, Purple = Low 💡)',
              fontsize=16, fontweight='bold')
    
    # Create layout
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Draw graph
    # 1. Draw all edges (light gray)
    nx.draw_networkx_edges(G, pos, alpha=0.3, width=1, edge_color='gray',
                          arrows=True, arrowsize=20, arrowstyle='->')
    
    # 2. Draw nodes with activation colors
    node_colors = []
    node_sizes = []
    
    for node in G.nodes():
        activation = activated.get(node, 0)
        
        if activation >= 0.8:
            # High activation - yellow/gold
            color = '#FFD700'  # Gold
            size = 2000
        elif activation >= 0.5:
            # Medium activation - orange
            color = '#FF8C00'
            size = 1500
        elif activation >= 0.3:
            # Low activation - red
            color = '#FF4500'
            size = 1200
        elif activation > 0:
            # Trace activation - purple
            color = '#9370DB'
            size = 1000
        else:
            # No activation - light gray
            color = '#D3D3D3'
            size = 800
        
        node_colors.append(color)
        node_sizes.append(size)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, 
                           node_color=node_colors,
                           node_size=node_sizes,
                           alpha=0.9)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    
    # Add legend
    legend_elements = [
        mpatches.Patch(facecolor='#FFD700', edgecolor='black', label='🔥 High Activation (≥0.8)'),
        mpatches.Patch(facecolor='#FF8C00', edgecolor='black', label='⚡ Medium (≥0.5)'),
        mpatches.Patch(facecolor='#FF4500', edgecolor='black', label='💡 Low (≥0.3)'),
        mpatches.Patch(facecolor='#9370DB', edgecolor='black', label='🌱 Trace (>0)'),
        mpatches.Patch(facecolor='#D3D3D3', edgecolor='black', label='⊘ No Activation')
    ]
    plt.legend(handles=legend_elements, loc='upper right', fontsize=10)
    
    # Add stats
    stats = get_stats()
    plt.text(0.02, 0.98, 
             f'📊 Stats:\n   Nodes: {stats["nodes"]}\n   Facts: {stats["facts"]}',
             transform=plt.gca().transAxes,
             fontsize=11, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    # Remove axes
    plt.axis('off')
    
    # Adjust layout
    plt.tight_layout()
    
    # Save or show
    if output_file:
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"✓ Saved visualization to {output_file}")
    else:
        plt.show()


def draw_full_graph(output_file=None):
    """
    Draw the complete knowledge graph without activation highlighting.
    
    Args:
        output_file: Optional file to save the visualization
    """
    # Create directed graph
    G = nx.DiGraph()
    
    # Add all nodes and edges
    for source, relations in graph.items():
        for relation, targets in relations.items():
            for target in targets:
                G.add_edge(source, target, relation=relation)
    
    # Setup figure
    plt.figure(figsize=(14, 10))
    plt.title('🧠 Complete Knowledge Graph\n(Semantic Network Structure)', 
              fontsize=16, fontweight='bold')
    
    # Create layout
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    # Draw graph
    nx.draw_networkx_edges(G, pos, alpha=0.4, width=2, edge_color='#4682B4',
                          arrows=True, arrowsize=25, arrowstyle='->')
    
    nx.draw_networkx_nodes(G, pos, node_color='#4169E1', node_size=2000, alpha=0.8)
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
    
    # Add stats
    stats = get_stats()
    plt.text(0.02, 0.98,
             f'📊 Stats:\n   Nodes: {stats["nodes"]}\n   Facts: {stats["facts"]}',
             transform=plt.gca().transAxes,
             fontsize=11, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.axis('off')
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"✓ Saved to {output_file}")
    else:
        plt.show()


def show_activation_stats(concept):
    """
    Show activation statistics in text format.
    
    Args:
        concept: The concept to analyze
    """
    if not concept:
        return "No concept specified."
    
    node_id = lookup_concept(concept)
    if not node_id:
        return f"Concept '{concept}' not found."
    
    activated = spread_activation(node_id, depth=2, threshold=0.05)
    
    if not activated:
        return f"No nodes activated for '{concept}'."
    
    sorted_nodes = sorted(activated.items(), key=lambda x: x[1], reverse=True)
    
    output = [f"\n🧠 Activation Analysis for '{concept}':"]
    output.append("=" * 60)
    
    # Calculate statistics
    total_energy = sum(activated.values())
    avg_activation = total_energy / len(activated) if activated else 0
    
    output.append(f"📊 Statistics:")
    output.append(f"   • Starting node: {concept} (1.0)")
    output.append(f"   • Nodes activated: {len(activated)}")
    output.append(f"   • Total energy: {total_energy:.3f}")
    output.append(f"   • Average activation: {avg_activation:.3f}")
    output.append("")
    output.append("📈 Activation Levels:")
    
    # Categorize by activation level
    high = [n for n, s in sorted_nodes if s >= 0.8]
    medium = [n for n, s in sorted_nodes if 0.5 <= s < 0.8]
    low = [n for n, s in sorted_nodes if 0.3 <= s < 0.5]
    trace = [n for n, s in sorted_nodes if 0 < s < 0.3]
    
    if high:
        output.append(f"   🔥 HIGH (≥0.8):    {', '.join(high)}")
    if medium:
        output.append(f"   ⚡ MEDIUM (≥0.5):  {', '.join(medium)}")
    if low:
        output.append(f"   💡 LOW (≥0.3):    {', '.join(low)}")
    if trace:
        output.append(f"   🌱 TRACE (<0.3):  {', '.join(trace)}")
    
    return "\n".join(output)

