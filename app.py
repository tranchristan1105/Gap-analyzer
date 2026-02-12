import gradio as gr
from document_loader import load_document
from llm_comparator import compare_documents
import os

def process_documents(file1, file2, api_key, provider):
    """
    Callback function for Gradio to handle document processing and comparison.
    """
    if not file1 or not file2:
        return "⚠️ Please upload both documents to start the comparison."
    
    if not api_key:
        return "⚠️ Please enter your API Key."

    # file1 and file2 are file paths when type="filepath"
    try:
        doc1_text = load_document(file1)
        doc2_text = load_document(file2)
    except Exception as e:
        return f"Error loading documents: {str(e)}"
    
    if "Error" in doc1_text:
        return f"❌ Document 1 Error: {doc1_text}"
    if "Error" in doc2_text:
        return f"❌ Document 2 Error: {doc2_text}"
    
    if len(doc1_text.strip()) == 0:
        return "❌ Document 1 appears to be empty."
    if len(doc2_text.strip()) == 0:
        return "❌ Document 2 appears to be empty."

    return compare_documents(doc1_text, doc2_text, api_key, provider)

# Define the Gradio Interface
with gr.Blocks(theme=gr.themes.Soft(), title="Document Comparator AI") as app:
    gr.Markdown(
        """
        # 📄 Document Comparator AI
        Upload two documents (PDF, DOCX, or TXT) and use an LLM to identify differences, similarities, and provide a summary.
        """
    )
    
    with gr.Row():
        with gr.Column():
            file1_input = gr.File(label="📂 Upload Document 1", type="filepath", file_types=[".pdf", ".docx", ".txt"])
        with gr.Column():
            file2_input = gr.File(label="📂 Upload Document 2", type="filepath", file_types=[".pdf", ".docx", ".txt"])
            
    with gr.Row():
        api_key_input = gr.Textbox(
            label="🔑 API Key", 
            type="password", 
            placeholder="sk-...", 
            info="Enter your OpenAI or Google Gemini API Key. It is not stored."
        )
        provider_input = gr.Dropdown(
            choices=["OpenAI", "Google Gemini"], 
            value="OpenAI", 
            label="🧠 LLM Provider",
             info="Select the AI model provider you want to use."
        )
        
    compare_btn = gr.Button("🔍 Compare Documents", variant="primary", size="lg")
    
    gr.Markdown("### 📝 Comparison Result")
    output_result = gr.Markdown(label="Comparison Result", value="Result will appear here...")
    
    compare_btn.click(
        fn=process_documents,
        inputs=[file1_input, file2_input, api_key_input, provider_input],
        outputs=output_result
    )

if __name__ == "__main__":
    app.launch(server_name="127.0.0.1", server_port=7860)
