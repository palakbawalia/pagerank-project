<<<<<<< HEAD
import numpy as np

def gauss_seidel_pagerank(G, damping=0.85, max_iterations=100, tolerance=1e-6):
    
    pages = list(G.nodes())
    n = len(pages)
    index = {page: i for i, page in enumerate(pages)}
    
    rank = np.ones(n) / n
    
    convergence_history = []
    
    for iteration in range(max_iterations):
        old_rank = rank.copy()
        
        for i, page in enumerate(pages):
            incoming_pages = list(G.predecessors(page))
            
            incoming_sum = 0
            for incoming in incoming_pages:
                j = index[incoming]
                out_links = G.out_degree(incoming)
                if out_links > 0:
                    incoming_sum += rank[j] / out_links
            
            rank[i] = (1 - damping) / n + damping * incoming_sum
        
        error = np.sum(np.abs(rank - old_rank))
        convergence_history.append(error)
        
        if error < tolerance:
            print(f"Converged after {iteration + 1} iterations!")
            break
    
    result = {pages[i]: rank[i] for i in range(n)}
=======
import numpy as np

def gauss_seidel_pagerank(G, damping=0.85, max_iterations=100, tolerance=1e-6):
    
    pages = list(G.nodes())
    n = len(pages)
    index = {page: i for i, page in enumerate(pages)}
    
    rank = np.ones(n) / n
    
    convergence_history = []
    
    for iteration in range(max_iterations):
        old_rank = rank.copy()
        
        for i, page in enumerate(pages):
            incoming_pages = list(G.predecessors(page))
            
            incoming_sum = 0
            for incoming in incoming_pages:
                j = index[incoming]
                out_links = G.out_degree(incoming)
                if out_links > 0:
                    incoming_sum += rank[j] / out_links
            
            rank[i] = (1 - damping) / n + damping * incoming_sum
        
        error = np.sum(np.abs(rank - old_rank))
        convergence_history.append(error)
        
        if error < tolerance:
            print(f"Converged after {iteration + 1} iterations!")
            break
    
    result = {pages[i]: rank[i] for i in range(n)}
>>>>>>> 3242fba5bfe8b837279f6ee2d5b7d25623ffd6a0
    return result, convergence_history