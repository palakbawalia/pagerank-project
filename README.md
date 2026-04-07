# PageRank Visualizer — Gauss-Seidel Method

## 📌 Overview

This project implements the **PageRank algorithm using the Gauss-Seidel iterative method**.
It provides an **interactive GUI application** where users can create graphs manually or fetch real web data and visualize page rankings.

---

## 🎯 Features

* Interactive **Graph Builder (GUI)**
* Add, connect, delete, and rename nodes visually
* Real-time **PageRank computation using Gauss-Seidel**
* **Web Crawler** to fetch real website links
* Graph visualization with node size representing rank
* Convergence plot of iterative method
* Clean modular design (separation of concerns)

---

## 🧠 Algorithm Used

* **Gauss-Seidel Iterative Method**
* Damping factor (default = 0.85)
* Convergence based on tolerance

---

## 📁 Project Structure

* `app.py` → Main GUI application (Tkinter)
* `graph.py` → Graph creation logic
* `pagerank.py` → Gauss-Seidel PageRank implementation
* `crawler.py` → Fetches real web links
* `visualize.py` → Graph + convergence plotting
* `main.py` → Entry point to run the application

---

## ⚙️ Requirements

Install dependencies:

pip install numpy matplotlib networkx requests beautifulsoup4

---

## ▶️ How to Run

1. Activate virtual environment:
   venv\Scripts\activate

2. Run the project:
   python main.py

---

## 🖥️ How to Use

### Graph Builder

* Click **+ Add Node** to create pages
* Use **Add Link** to connect nodes
* Click **Run PageRank** to compute rankings

### Web Crawler

* Enter a website URL
* Click **Fetch Links**
* Run PageRank on real data

---

## 📊 Output

* Node size represents importance (PageRank score)
* Ranked list of pages
* Convergence graph showing iterative stability

---

## 🎓 Learning Outcomes

* Understanding of PageRank algorithm
* Application of Gauss-Seidel method
* Graph theory and network analysis
* GUI development using Tkinter
* Real-world data handling via web scraping

---

## 💡 Future Improvements

* Add Jacobi method for comparison
* Improve UI/UX design
* Add animation for iterations
* Support larger graphs

---

## 👩‍💻 Author

Palak

---
