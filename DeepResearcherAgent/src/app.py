import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from src.query import query_search
from src.reasoning import synthesize
from src.export import export_pdf

# --------- Helper: Load docs by index ---------
def load_docs(indices):
    docs = []
    all_files = sorted(os.listdir("data"))
    for i in indices:
        if i < len(all_files):
            file_path = os.path.join("data", all_files[i])
            with open(file_path, "r", encoding="utf-8") as f:
                docs.append(f.read())  # only return content, no filenames
    return docs


# --------- Streamlit UI ---------
st.title("🔍 Deep Researcher Agent")
query = st.text_input("Enter your research query:")

if st.button("Search"):
    indices, distances = query_search(query)
    docs = load_docs(indices)

    # Combine docs for summary
    combined_text = " ".join(docs)
    summary = synthesize([combined_text]) if combined_text else "No summary available."

    # Show summary only
    st.subheader("Research Summary:")
    st.write(summary)

    # Export button
    if st.button("Export as PDF"):
        export_pdf(summary)
        st.success("✅ PDF Exported!")
