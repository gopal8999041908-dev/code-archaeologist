import ast
import os

def extract_functions(file_path):
    # This dictionary will store our results
    result = {"defines": [], "calls": []}
    
    # Open and read the file
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        source = f.read()
    
    # Parse the code into a tree we can analyze
    try:
        tree = ast.parse(source)
    except:
        print(f"Could not parse {file_path}")
        return result
    
    # Walk through every part of the code tree
    for node in ast.walk(tree):
        # If we find a function definition, save its name
        if isinstance(node, ast.FunctionDef):
            result["defines"].append(node.name)
        
        # If we find a function call, save its name
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                result["calls"].append(node.func.id)
    
    return result

# This runs only when you start this file directly
if __name__ == "__main__":
    file = input("Enter the path of a .py file to analyze: ")
    results = extract_functions(file)
    print("\n--- RESULTS ---")
    print("Functions defined:", results["defines"])
    print("Functions called:", results["calls"])