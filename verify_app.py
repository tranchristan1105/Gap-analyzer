import os
from document_loader import load_document
from llm_comparator import compare_documents

def create_dummy_files():
    with open("test_doc1.txt", "w", encoding="utf-8") as f:
        f.write("This is a test document. It contains some basic text about AI.")
    
    with open("test_doc2.txt", "w", encoding="utf-8") as f:
        f.write("This is a test document. It contains some basic text about Artificial Intelligence.")

def test_document_loading():
    print("Testing Document Loading...")
    doc1 = load_document("test_doc1.txt")
    doc2 = load_document("test_doc2.txt")
    
    if "Error" in doc1 or "Error" in doc2:
        print("FAILED: Error loading documents.")
    else:
        print(f"SUCCESS: Loaded documents.\nDoc1: {doc1}\nDoc2: {doc2}")

def test_llm_mock():
    print("\nTesting LLM Mock (Input Validation)...")
    # Test without API key
    res = compare_documents("txt1", "txt2", "", "OpenAI")
    if res == "Please provide an API Key.":
        print("SUCCESS: Detected missing API Key.")
    else:
        print(f"FAILED: Validation check. Got: {res}")

if __name__ == "__main__":
    create_dummy_files()
    test_document_loading()
    test_llm_mock()
    
    # Cleanup
    if os.path.exists("test_doc1.txt"): os.remove("test_doc1.txt")
    if os.path.exists("test_doc2.txt"): os.remove("test_doc2.txt")
