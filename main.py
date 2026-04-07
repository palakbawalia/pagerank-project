<<<<<<< HEAD
from app import launch

if __name__ == "__main__":
    launch()
=======
from graph import create_web_graph
from pagerank import gauss_seidel_pagerank
from visualize import visualize_graph, visualize_convergence, print_rankings

def main():
    print("Step 1: Building the web graph...")
    G = create_web_graph()
    print(f"Graph created with {G.number_of_nodes()} pages and {G.number_of_edges()} links")
    
    print("\nStep 2: Running Gauss-Seidel PageRank algorithm...")
    ranks, convergence_history = gauss_seidel_pagerank(G)
    
    print("\nStep 3: Displaying results...")
    print_rankings(ranks)
    
    print("\nStep 4: Generating visualisations...")
    visualize_graph(G, ranks)
    visualize_convergence(convergence_history)
    
    print("\nDone! Check your project folder for:")
    print("  - pagerank_graph.png")
    print("  - convergence_plot.png")

if __name__ == "__main__":
    main()
>>>>>>> 3242fba5bfe8b837279f6ee2d5b7d25623ffd6a0
