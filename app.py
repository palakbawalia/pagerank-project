import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading
from graph import create_web_graph
from pagerank import gauss_seidel_pagerank
from crawler import crawl_website

class PageRankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PageRank Visualiser — Gauss-Seidel Method")
        self.root.geometry("1200x750")
        self.root.configure(bg="#1e1e2e")

        self.nodes = {}
        self.edges = []
        self.selected_node = None
        self.dragging = False
        self.drag_start = None
        self.node_counter = 1
        self.crawled_data = None

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TNotebook", background="#1e1e2e", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#2e2e4e",
                            foreground="white", padding=[15, 8],
                            font=("Arial", 11, "bold"))
        self.style.map("TNotebook.Tab",
                      background=[("selected", "#7c3aed")],
                      foreground=[("selected", "white")])

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tab1 = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab2 = tk.Frame(self.notebook, bg="#1e1e2e")
        self.tab3 = tk.Frame(self.notebook, bg="#1e1e2e")

        self.notebook.add(self.tab1, text="  Graph Builder  ")
        self.notebook.add(self.tab2, text="  Web Crawler  ")
        self.notebook.add(self.tab3, text="  Results  ")

        self.build_tab1()
        self.build_tab2()
        self.build_tab3()

    def build_tab1(self):
        top = tk.Frame(self.tab1, bg="#2e2e4e", pady=8)
        top.pack(fill=tk.X, padx=10, pady=(10, 0))

        tk.Label(top, text="Graph Builder", bg="#2e2e4e",
                fg="white", font=("Arial", 13, "bold")).pack(side=tk.LEFT, padx=15)

        btn_style = {"bg": "#7c3aed", "fg": "white", "font": ("Arial", 10, "bold"),
                    "relief": tk.FLAT, "padx": 12, "pady": 5, "cursor": "hand2"}

        tk.Button(top, text="+ Add Node", command=self.add_node,
                 **btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(top, text="Add Link", command=self.start_link_mode,
                 bg="#059669", fg="white", font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=12, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(top, text="Delete Selected", command=self.delete_selected,
                 bg="#dc2626", fg="white", font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=12, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(top, text="Clear All", command=self.clear_all,
                 bg="#6b7280", fg="white", font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=12, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=5)
        tk.Button(top, text="Run PageRank", command=self.run_pagerank_tab1,
                 bg="#d97706", fg="white", font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=12, pady=5,
                 cursor="hand2").pack(side=tk.RIGHT, padx=15)

        self.link_mode = False
        self.link_source = None

        self.status_var = tk.StringVar(value="Click '+ Add Node' to start building your graph")
        tk.Label(self.tab1, textvariable=self.status_var, bg="#1e1e2e",
                fg="#a78bfa", font=("Arial", 10)).pack(pady=5)

        self.canvas = tk.Canvas(self.tab1, bg="#12121f",
                               highlightthickness=1,
                               highlightbackground="#7c3aed")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Double-Button-1>", self.on_double_click)

    def build_tab2(self):
        tk.Label(self.tab2, text="Web Crawler — Real Website Data",
                bg="#1e1e2e", fg="white",
                font=("Arial", 14, "bold")).pack(pady=(20, 10))

        tk.Label(self.tab2,
                text="Enter a website URL and the app will fetch real links and build a graph automatically",
                bg="#1e1e2e", fg="#a78bfa",
                font=("Arial", 10)).pack()

        url_frame = tk.Frame(self.tab2, bg="#1e1e2e")
        url_frame.pack(pady=20)

        tk.Label(url_frame, text="Website URL:", bg="#1e1e2e",
                fg="white", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)

        self.url_entry = tk.Entry(url_frame, width=45, font=("Arial", 11),
                                 bg="#2e2e4e", fg="white",
                                 insertbackground="white",
                                 relief=tk.FLAT)
        self.url_entry.pack(side=tk.LEFT, padx=5, ipady=6)
        self.url_entry.insert(0, "https://en.wikipedia.org/wiki/Python_(programming_language)")

        tk.Button(url_frame, text="Fetch Links",
                 command=self.fetch_web_data,
                 bg="#7c3aed", fg="white",
                 font=("Arial", 11, "bold"),
                 relief=tk.FLAT, padx=15, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=10)

        links_frame = tk.Frame(self.tab2, bg="#2e2e4e")
        links_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        tk.Label(links_frame, text="Links found on page:",
                bg="#2e2e4e", fg="#a78bfa",
                font=("Arial", 10, "bold")).pack(anchor=tk.W, padx=10, pady=5)

        self.links_text = tk.Text(links_frame, height=12,
                                 bg="#12121f", fg="#e2e8f0",
                                 font=("Courier", 10),
                                 relief=tk.FLAT)
        self.links_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        self.crawl_status = tk.StringVar(value="Enter a URL and click Fetch Links")
        tk.Label(self.tab2, textvariable=self.crawl_status,
                bg="#1e1e2e", fg="#10b981",
                font=("Arial", 10)).pack(pady=5)

        tk.Button(self.tab2, text="Run PageRank on Web Data",
                 command=self.run_pagerank_web,
                 bg="#d97706", fg="white",
                 font=("Arial", 12, "bold"),
                 relief=tk.FLAT, padx=20, pady=8,
                 cursor="hand2").pack(pady=10)

    def build_tab3(self):
        tk.Label(self.tab3, text="PageRank Results",
                bg="#1e1e2e", fg="white",
                font=("Arial", 14, "bold")).pack(pady=(15, 5))

        results_frame = tk.Frame(self.tab3, bg="#1e1e2e")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        left = tk.Frame(results_frame, bg="#2e2e4e")
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        tk.Label(left, text="Rankings", bg="#2e2e4e",
                fg="#a78bfa", font=("Arial", 11, "bold")).pack(pady=8)

        self.results_text = tk.Text(left, bg="#12121f",
                                   fg="#e2e8f0",
                                   font=("Courier", 11),
                                   relief=tk.FLAT)
        self.results_text.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        right = tk.Frame(results_frame, bg="#2e2e4e")
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        tk.Label(right, text="Convergence Plot",
                bg="#2e2e4e", fg="#a78bfa",
                font=("Arial", 11, "bold")).pack(pady=8)

        self.plot_frame = tk.Frame(right, bg="#12121f")
        self.plot_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        btn_frame = tk.Frame(self.tab3, bg="#1e1e2e")
        btn_frame.pack(pady=8)

        tk.Button(btn_frame, text="Save Graph Image",
                 command=self.save_graph,
                 bg="#059669", fg="white",
                 font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=15, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=10)

        tk.Button(btn_frame, text="Save Convergence Plot",
                 command=self.save_convergence,
                 bg="#7c3aed", fg="white",
                 font=("Arial", 10, "bold"),
                 relief=tk.FLAT, padx=15, pady=5,
                 cursor="hand2").pack(side=tk.LEFT, padx=10)

    def add_node(self):
        name = f"P{self.node_counter}"
        self.node_counter += 1
        x = 150 + (len(self.nodes) % 5) * 120
        y = 150 + (len(self.nodes) // 5) * 120
        self.nodes[name] = {"x": x, "y": y, "rank": 0.1}
        self.redraw_canvas()
        self.status_var.set(f"Node '{name}' added. Click 'Add Link' to connect nodes.")

    def start_link_mode(self):
        if len(self.nodes) < 2:
            messagebox.showwarning("Need Nodes",
                                  "Add at least 2 nodes before creating links!")
            return
        self.link_mode = True
        self.link_source = None
        self.status_var.set("LINK MODE: Click source node, then destination node")
        self.canvas.configure(cursor="crosshair")

    def delete_selected(self):
        if self.selected_node:
            node = self.selected_node
            self.edges = [(s, t) for s, t in self.edges
                         if s != node and t != node]
            del self.nodes[node]
            self.selected_node = None
            self.redraw_canvas()
            self.status_var.set(f"Node '{node}' deleted")
        else:
            messagebox.showinfo("Select First", "Click a node to select it first")

    def clear_all(self):
        self.nodes = {}
        self.edges = []
        self.selected_node = None
        self.link_mode = False
        self.node_counter = 1
        self.canvas.delete("all")
        self.status_var.set("Canvas cleared. Click '+ Add Node' to start again.")

    def on_canvas_click(self, event):
        if self.link_mode:
            clicked = self.get_node_at(event.x, event.y)
            if clicked:
                if self.link_source is None:
                    self.link_source = clicked
                    self.status_var.set(f"Source: '{clicked}' — now click destination node")
                    self.redraw_canvas()
                else:
                    if clicked != self.link_source:
                        edge = (self.link_source, clicked)
                        if edge not in self.edges:
                            self.edges.append(edge)
                            self.status_var.set(
                                f"Link added: {self.link_source} → {clicked}. "
                                f"Click more nodes or press 'Add Link' again.")
                        else:
                            self.status_var.set("Link already exists!")
                    self.link_mode = False
                    self.link_source = None
                    self.canvas.configure(cursor="")
                    self.redraw_canvas()
            return

        clicked = self.get_node_at(event.x, event.y)
        if clicked:
            self.selected_node = clicked
            self.dragging = True
            self.drag_start = (event.x, event.y)
        else:
            self.selected_node = None
        self.redraw_canvas()

    def on_drag(self, event):
        if self.dragging and self.selected_node:
            self.nodes[self.selected_node]["x"] = event.x
            self.nodes[self.selected_node]["y"] = event.y
            self.redraw_canvas()

    def on_release(self, event):
        self.dragging = False

    def on_double_click(self, event):
        clicked = self.get_node_at(event.x, event.y)
        if clicked:
            new_name = simpledialog.askstring(
                "Rename Node", f"Enter new name for '{clicked}':",
                initialvalue=clicked)
            if new_name and new_name != clicked and new_name not in self.nodes:
                self.nodes[new_name] = self.nodes.pop(clicked)
                self.edges = [
                    (new_name if s == clicked else s,
                     new_name if t == clicked else t)
                    for s, t in self.edges
                ]
                if self.selected_node == clicked:
                    self.selected_node = new_name
                self.redraw_canvas()

    def get_node_at(self, x, y, radius=30):
        for name, data in self.nodes.items():
            dx = x - data["x"]
            dy = y - data["y"]
            if (dx * dx + dy * dy) ** 0.5 <= radius:
                return name
        return None

    def redraw_canvas(self):
        self.canvas.delete("all")

        for source, target in self.edges:
            if source in self.nodes and target in self.nodes:
                sx = self.nodes[source]["x"]
                sy = self.nodes[source]["y"]
                tx = self.nodes[target]["x"]
                ty = self.nodes[target]["y"]
                self.canvas.create_line(
                    sx, sy, tx, ty,
                    fill="#a78bfa", width=2,
                    arrow=tk.LAST, arrowshape=(12, 15, 5))

        for name, data in self.nodes.items():
            x, y = data["x"], data["y"]
            rank = data.get("rank", 0.1)
            radius = max(25, min(55, int(rank * 200)))

            color = "#7c3aed"
            if self.selected_node == name:
                color = "#f59e0b"
            elif self.link_source == name:
                color = "#10b981"

            self.canvas.create_oval(
                x - radius, y - radius,
                x + radius, y + radius,
                fill=color, outline="#e2e8f0",
                width=2)

            self.canvas.create_text(
                x, y, text=name,
                fill="white",
                font=("Arial", 11, "bold"))

            if rank > 0.1:
                self.canvas.create_text(
                    x, y + radius + 12,
                    text=f"{rank:.3f}",
                    fill="#a78bfa",
                    font=("Arial", 9))

    def run_pagerank_tab1(self):
        if len(self.nodes) < 2:
            messagebox.showwarning("Not Enough Nodes",
                                  "Add at least 2 nodes and some links!")
            return
        if len(self.edges) == 0:
            messagebox.showwarning("No Links",
                                  "Add at least one link between nodes!")
            return

        G = nx.DiGraph()
        G.add_nodes_from(self.nodes.keys())
        G.add_edges_from(self.edges)

        ranks, history = gauss_seidel_pagerank(G)

        for name in self.nodes:
            self.nodes[name]["rank"] = ranks.get(name, 0.1)

        self.redraw_canvas()
        self.show_results(ranks, history, G)
        self.notebook.select(self.tab3)
        self.status_var.set("PageRank computed! Check Results tab.")

    def fetch_web_data(self):
        url = self.url_entry.get().strip()
        if not url.startswith("http"):
            messagebox.showerror("Invalid URL",
                                "URL must start with http:// or https://")
            return

        self.crawl_status.set("Fetching links... please wait")
        self.links_text.delete(1.0, tk.END)
        self.root.update()

        def crawl():
            data, error = crawl_website(url, max_links=10)
            if error:
                self.root.after(0, lambda: self.crawl_status.set(f"Error: {error}"))
                self.root.after(0, lambda: messagebox.showerror("Crawl Error", error))
                return

            self.crawled_data = data
            display = f"Source URL: {url}\n"
            display += f"Pages found: {len(data['pages'])}\n"
            display += f"Links built: {len(data['edges'])}\n\n"
            display += "Pages discovered:\n"
            for page in data['pages']:
                full = data['url_map'].get(page, '')
                display += f"  {page:<20} → {full}\n"
            display += "\nLinks (edges):\n"
            for s, t in data['edges']:
                display += f"  {s} → {t}\n"

            self.root.after(0, lambda: self.links_text.insert(tk.END, display))
            self.root.after(0, lambda: self.crawl_status.set(
                f"Found {len(data['pages'])} pages and "
                f"{len(data['edges'])} links. Ready to run PageRank!"))

        thread = threading.Thread(target=crawl, daemon=True)
        thread.start()

    def run_pagerank_web(self):
        if not self.crawled_data:
            messagebox.showwarning("No Data",
                                  "Fetch web data first by clicking 'Fetch Links'!")
            return

        G = nx.DiGraph()
        G.add_nodes_from(self.crawled_data['pages'])
        G.add_edges_from(self.crawled_data['edges'])

        ranks, history = gauss_seidel_pagerank(G)

        self.show_results(ranks, history, G)
        self.notebook.select(self.tab3)

    def show_results(self, ranks, history, G):
        self.current_ranks = ranks
        self.current_history = history
        self.current_G = G

        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END,
            "=" * 42 + "\n")
        self.results_text.insert(tk.END,
            "     PAGERANK RESULTS (Gauss-Seidel)\n")
        self.results_text.insert(tk.END,
            "=" * 42 + "\n\n")

        sorted_ranks = sorted(ranks.items(),
                             key=lambda x: x[1], reverse=True)

        for i, (page, rank) in enumerate(sorted_ranks, 1):
            bar = "█" * int(rank * 80)
            self.results_text.insert(tk.END,
                f"#{i} {page:<12} {rank:.4f}  {bar}\n")

        self.results_text.insert(tk.END,
            f"\nConverged in {len(history)} iterations\n")
        self.results_text.insert(tk.END,
            f"Final error: {history[-1]:.2e}\n")

        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        fig, ax = plt.subplots(figsize=(5, 4),
                              facecolor="#12121f")
        ax.set_facecolor("#12121f")
        ax.plot(history, color="#a78bfa",
               linewidth=2, marker='o',
               markersize=3)
        ax.set_title("Gauss-Seidel Convergence",
                    color="white", fontsize=11)
        ax.set_xlabel("Iteration", color="#a78bfa")
        ax.set_ylabel("Error", color="#a78bfa")
        ax.set_yscale('log')
        ax.tick_params(colors="#a78bfa")
        ax.grid(True, alpha=0.2, color="#a78bfa")
        for spine in ax.spines.values():
            spine.set_edgecolor("#7c3aed")
        plt.tight_layout()

        canvas_widget = FigureCanvasTkAgg(fig, master=self.plot_frame)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        plt.close(fig)

    def save_graph(self):
        if not hasattr(self, 'current_G'):
            messagebox.showwarning("No Results",
                                  "Run PageRank first!")
            return

        pos = nx.spring_layout(self.current_G, seed=42)
        sizes = [self.current_ranks[n] * 10000
                for n in self.current_G.nodes()]
        colors = [self.current_ranks[n]
                 for n in self.current_G.nodes()]

        fig, ax = plt.subplots(figsize=(10, 7))
        nx.draw_networkx(self.current_G, pos,
                        node_size=sizes,
                        node_color=colors,
                        cmap=plt.cm.YlOrRd,
                        arrows=True, ax=ax,
                        font_color='black',
                        font_weight='bold')
        ax.set_title("PageRank Visualisation — Gauss-Seidel Method")
        ax.axis('off')
        plt.tight_layout()
        plt.savefig('pagerank_graph.png', dpi=150,
                   bbox_inches='tight')
        plt.close()
        messagebox.showinfo("Saved", "pagerank_graph.png saved!")

    def save_convergence(self):
        if not hasattr(self, 'current_history'):
            messagebox.showwarning("No Results",
                                  "Run PageRank first!")
            return

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(self.current_history, color='blue',
               linewidth=2, marker='o', markersize=4)
        ax.set_title("Gauss-Seidel Convergence")
        ax.set_xlabel("Iteration Number")
        ax.set_ylabel("Total Error")
        ax.set_yscale('log')
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('convergence_plot.png', dpi=150,
                   bbox_inches='tight')
        plt.close()
        messagebox.showinfo("Saved", "convergence_plot.png saved!")


def launch():
    root = tk.Tk()
    app = PageRankApp(root)
    root.mainloop()