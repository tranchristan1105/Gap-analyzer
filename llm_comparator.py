import os
import openai
import google.generativeai as genai

def compare_documents(doc1_text, doc2_text, api_key, provider="OpenAI"):
    """
    Compares two documents using the specified LLM provider.
    
    Args:
        doc1_text (str): Content of the first document.
        doc2_text (str): Content of the second document.
        api_key (str): API Key for the provider.
        provider (str): "OpenAI" or "Google Gemini".
        
    Returns:
        str: Comparison result or error message.
    """
    
    if not doc1_text or not doc2_text:
        return "Please upload two valid documents."
    
    if not api_key:
        return "Please provide an API Key."

    prompt = f"""
    You are an expert document analyst. Compare the following two documents and provide a detailed analysis.
    
    Structure your response as follows:
    1. **Executive Summary**: Briefly summarize the key differences and similarities.
    2. **Key Similarities**: List the main points where the documents align.
    3. **Key Differences**: List the main points where the documents diverge.
    4. **Detailed Analysis**: specific clauses, sections, or content that differs significantly.
    5. **Conclusion**: A final wrap-up.

    Document 1:
    {doc1_text[:10000]} 
    (truncated if too long...)

    Document 2:
    {doc2_text[:10000]}
    (truncated if too long...)
    """
    # Note: Truncation is a simple safeguard. Production apps should handle token limits more robustly.

    try:
        if provider == "OpenAI":
            client = openai.OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o", # Or gpt-3.5-turbo if preferred
                messages=[
                    {"role": "system", "content": "You are a helpful assistant for comparing documents."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content

        elif provider == "Google Gemini":
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content(prompt)
            return response.text

        else:
            return "Invalid provider selected."

    except Exception as e:
        return f"Error during comparison: {str(e)}"
