# -----------------------------------------------------------
# Main entry point for the Semantic Chatbot
# -----------------------------------------------------------
from engine import answer, get_stats, visualize_activation
from knowledge import save_to_file, graph
from visualizer import draw_graph_with_activation, draw_full_graph, show_activation_stats

def main():
    print("=" * 60)
    print("🧠 SEMANTIC CHATBOT - Brain-Inspired Knowledge System")
    print("=" * 60)
    print("\n📝 Modes:")
    print("   1. ASK: Ask questions about stored knowledge")
    print("   2. LEARN: Add new facts automatically")
    print()
    print("📚 Examples:")
    print("   - Where are apples grown? (ASK)")
    print("   - What is python? (ASK)")
    print("   - Apple used in pie (LEARN)")
    print("   - apple (SHOW ALL INFO)")
    print("   - viz: apple (VISUALIZE)")
    print()
    print("💡 Commands:")
    print("   'stats' - Show knowledge graph statistics")
    print("   'activate: <concept>' - Show activation levels (text)")
    print("   'viz: <concept>' - Draw visual activation graph")
    print("   'viz: full' - Draw complete knowledge graph")
    print("   'exit' - Save and quit\n")
    print("-" * 60)
    
    while True:
        try:
            q = input("\n💬 You: ")
            q_lower = q.lower().strip()
            
            if q_lower in ['exit', 'quit', 'bye']:
                # Save learned facts before exiting
                save_to_file()
                stats = get_stats()
                print(f"\n💾 Saved knowledge graph with {stats['facts']} facts")
                print("👋 Goodbye! Keep learning!")
                break
            
            if not q_lower:
                continue
            
            # Show statistics
            if q_lower == 'stats':
                stats = get_stats()
                print(f"\n📊 Knowledge Graph Statistics:")
                print(f"   • Concepts: {stats['nodes']}")
                print(f"   • Relations: {stats['relations']}")
                print(f"   • Total Facts: {stats['facts']}")
                continue
            
            # Visualize activation (text)
            if q_lower.startswith('activate:'):
                concept = q_lower.replace('activate:', '').strip()
                if concept:
                    viz = visualize_activation(concept)
                    print(viz)
                else:
                    print("❌ Please specify a concept. Example: activate: apple")
                continue
            
            # Visualize activation (graphical)
            if q_lower.startswith('viz:'):
                command = q_lower.replace('viz:', '').strip()
                
                if command == 'full' or command == '':
                    try:
                        draw_full_graph()
                    except Exception as e:
                        print(f"❌ Visualization error: {e}")
                else:
                    concept = command
                    try:
                        draw_graph_with_activation(concept)
                        stats = show_activation_stats(concept)
                        print(stats)
                    except Exception as e:
                        print(f"❌ Visualization error: {e}")
                continue
            
            # Get answer or learn
            response = answer(q)
            print(f"🤖 Bot: {response}")
            
        except KeyboardInterrupt:
            save_to_file()
            print("\n\n👋 Goodbye! Keep learning!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again with a different question.")

if __name__ == "__main__":
    main()
