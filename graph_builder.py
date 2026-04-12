import networkx as nx
from pyvis.network import Network
from extractor import extract_functions
from crawler import find_python_files

def build_graph(folder_path):
    # Create a directed graph (arrows show direction of calls)
    graph = nx.DiGraph()
    
    # First find all Python files in the folder
    all_files = find_python_files(folder_path)
    
    # Go through each file one by one
    for file_path in all_files:
        # Extract functions from this file
        result = extract_functions(file_path)
        
        # Add each defined function as a node (circle) in the graph
        for func in result["defines"]:
            graph.add_node(func)
        
        # Add arrows from defined functions to called functions
        for defined in result["defines"]:
            for called in result["calls"]:
                graph.add_edge(defined, called)
    
    # Create a visual network using pyvis
    net = Network(height="750px", width="100%", directed=True)
    net.from_nx(graph)
    
    # Save it as an HTML file you can open in browser
    net.save_graph("graph.html")
    print("Graph saved! Open graph.html in your browser to see it!")

# This runs when you start the script
# This runs only when you start this file directly
if __name__ == "__main__":
    folder = input("Enter the folder path to analyze: ")
    build_graph(folder)