import os
from crawler import find_python_files
from extractor import extract_functions
from graph_builder import build_graph
from doc_generator import generate_docs, save_docs

def run_agent(folder_path):
    print("\n🚀 Code Archaeologist Agent Starting...")
    print("="*50)
    
    # Step 1 - Crawl
    print("\n⏳ Step 1/4 - Crawling for Python files...")
    files = find_python_files(folder_path)
    print(f"✅ Found {len(files)} Python files!")
    
    # Step 2 - Extract
    print("\n⏳ Step 2/4 - Extracting functions...")
    all_results = {}
    for file in files:
        all_results[file] = extract_functions(file)
    print(f"✅ Extracted functions from {len(all_results)} files!")
    
    # Step 3 - Build Graph
    print("\n⏳ Step 3/4 - Building call graph...")
    build_graph(folder_path)
    print("✅ Graph saved as graph.html!")
    
    # Step 4 - Generate Docs
    print("\n⏳ Step 4/4 - Generating AI documentation...")
    for file_path, result in all_results.items():
        for func_name in result["defines"]:
            docs = generate_docs(func_name, f"def {func_name}(): pass")
            save_docs(func_name, docs)
    
    # Final Summary
    print("\n" + "="*50)
    print("🎉 AGENT COMPLETE! Here's your summary:")
    print(f"📁 Files scanned: {len(files)}")
    print(f"🔧 Functions documented: {sum(len(r['defines']) for r in all_results.values())}")
    print(f"🕸️  Graph saved: graph.html")
    print(f"📄 Docs saved in: /docs folder")
    print("="*50)

if __name__ == "__main__":
    folder = input("Enter the folder path to analyze: ")
    run_agent(folder)