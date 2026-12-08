
import streamlit as st
import tempfile
import os

from rag import build_rag_pipeline, get_answer


# 1. Page configuration

st.set_page_config(page_title="Document RAG Chatbot")

st.title("Document RAG Chatbot")

st.write("Upload a document and ask questions about it.")


# 2. Initialize vector store

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None


# 3. Upload document

uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "md", "docx"]
)


# 4. Process document

if uploaded_file is not None:

    if st.button("Process Document"):

        # Save uploaded file temporarily

        extension = os.path.splitext(uploaded_file.name)[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())

            temp_path = temp_file.name

        # Create RAG pipeline

        try:

            with st.spinner("Processing document..."):

                vector_store, doc_count, chunk_count = (
                    build_rag_pipeline(temp_path)
                )

                st.session_state.vector_store = vector_store

            st.success("Document processed successfully!")

            st.write("Documents loaded:", doc_count)
            st.write("Chunks created:", chunk_count)

        except Exception as e:

            st.error(f"Error: {e}")

        finally:

            os.remove(temp_path)


# 5. Ask questions

if st.session_state.vector_store is not None:

    st.subheader("Ask a question")

    question = st.text_input("Enter your question")

    if st.button("Get Answer"):

        if question:

            try:

                with st.spinner("Generating answer..."):

                    answer, sources = get_answer(
                        question,
                        st.session_state.vector_store
                    )

                st.write("### Answer")
                st.write(answer)

                with st.expander("Sources"):
                    for doc in sources:
                        label = doc.metadata.get("source", "document")
                        page = doc.metadata.get("page")
                        if page is not None:
                            label += f" (page {page + 1})"
                        st.markdown(f"**{label}**")
                        st.caption(doc.page_content[:300] + "...")

            except Exception as e:

                st.error(f"Error: {e}")

