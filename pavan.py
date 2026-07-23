from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import PyPDF2
from groq import Groq
import os

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY", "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"))

st.title("🧠 Smart AI Assistant Document Management (Using Groq API)")

# Upload file
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    # Read PDF
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        st.success("File uploaded and text extracted!")
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        st.stop()

    # Show options
    task = st.radio("Select task:", ["Ask Questions", "Summarize Document"])

    if task == "Ask Questions":
        user_question = st.text_input("Ask your question:")

        if user_question:
            with st.spinner("Thinking..."):
                try:
                    prompt = f"""Document content: {text}
                    
                    Based on the above document, answer this question: {user_question}"""
                    
                    response = client.chat.completions.create(
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        model="llama-3.3-70b-versatile",  # Updated to a supported model
                        temperature=0.7,
                        max_tokens=512
                    )
                    st.subheader("Answer:")
                    st.success(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Error processing question: {e}")

    elif task == "Summarize Document":
        if st.button("Summarize Now"):
            with st.spinner("Summarizing..."):
                try:
                    prompt = f"""Summarize this document into a concise paragraph:
                    
                    {text}"""
                    
                    response = client.chat.completions.create(
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        model="llama-3.3-70b-versatile",  # Updated to a supported model
                        temperature=0.7,
                        max_tokens=512
                    )
                    st.subheader("Summary:")
                    st.info(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Error summarizing document: {e}")