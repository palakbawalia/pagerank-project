<<<<<<< HEAD
import matplotlib.pyplot as plt
import networkx as nx

def visualize_graph(G, ranks):
    plt.figure(figsize=(10, 7))
    
    pos = nx.spring_layout(G, seed=42)
    
    node_sizes = [ranks[node] * 10000 for node in G.nodes()]
    
    node_colors = [ranks[node] for node in G.nodes()]
    
    nx.draw_networkx_nodes(G, pos,
                           node_size=node_sizes,
                           node_color=node_colors,
                           cmap=plt.cm.YlOrRd,
                           alpha=0.9)
    
    nx.draw_networkx_labels(G, pos,
                            font_size=12,
                            font_weight='bold')
    
    nx.draw_networkx_edges(G, pos,
                           edge_color='gray',
                           arrows=True,
                           arrowsize=20,
                           width=1.5)
    
    plt.title("PageRank Visualisation\n(Bigger node = Higher rank)",
              fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('pagerank_graph.png')
    plt.show()


def visualize_convergence(convergence_history):
    plt.figure(figsize=(10, 5))
    
    plt.plot(convergence_history,
             color='blue',
             linewidth=2,
             marker='o',
             markersize=4)
    
    plt.title("Gauss-Seidel Convergence\n(Error shrinking towards zero)",
              fontsize=14)
    plt.xlabel("Iteration Number", fontsize=12)
    plt.ylabel("Total Error", fontsize=12)
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('convergence_plot.png')
    plt.show()


def print_rankings(ranks):
    print("\n" + "="*40)
    print("       FINAL PAGERANK RESULTS")
    print("="*40)
    
    sorted_ranks = sorted(ranks.items(),
                          key=lambda x: x[1],
                          reverse=True)
    
    for position, (page, rank) in enumerate(sorted_ranks, 1):
        bar = "█" * int(rank * 100)
        print(f"Rank {position} | Page {page} | Score: {rank:.4f} | {bar}")
    
=======
import matplotlib.pyplot as plt
import networkx as nx

def visualize_graph(G, ranks):
    plt.figure(figsize=(10, 7))
    
    pos = nx.spring_layout(G, seed=42)
    
    node_sizes = [ranks[node] * 10000 for node in G.nodes()]
    
    node_colors = [ranks[node] for node in G.nodes()]
    
    nx.draw_networkx_nodes(G, pos,
                           node_size=node_sizes,
                           node_color=node_colors,
                           cmap=plt.cm.YlOrRd,
                           alpha=0.9)
    
    nx.draw_networkx_labels(G, pos,
                            font_size=12,
                            font_weight='bold')
    
    nx.draw_networkx_edges(G, pos,
                           edge_color='gray',
                           arrows=True,
                           arrowsize=20,
                           width=1.5)
    
    plt.title("PageRank Visualisation\n(Bigger node = Higher rank)",
              fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('pagerank_graph.png')
    plt.show()


def visualize_convergence(convergence_history):
    plt.figure(figsize=(10, 5))
    
    plt.plot(convergence_history,
             color='blue',
             linewidth=2,
             marker='o',
             markersize=4)
    
    plt.title("Gauss-Seidel Convergence\n(Error shrinking towards zero)",
              fontsize=14)
    plt.xlabel("Iteration Number", fontsize=12)
    plt.ylabel("Total Error", fontsize=12)
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('convergence_plot.png')
    plt.show()


def print_rankings(ranks):
    print("\n" + "="*40)
    print("       FINAL PAGERANK RESULTS")
    print("="*40)
    
    sorted_ranks = sorted(ranks.items(),
                          key=lambda x: x[1],
                          reverse=True)
    
    for position, (page, rank) in enumerate(sorted_ranks, 1):
        bar = "█" * int(rank * 100)
        print(f"Rank {position} | Page {page} | Score: {rank:.4f} | {bar}")
    
>>>>>>> 3242fba5bfe8b837279f6ee2d5b7d25623ffd6a0
    print("="*40)