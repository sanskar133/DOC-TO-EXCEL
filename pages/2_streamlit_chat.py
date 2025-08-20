import streamlit as st
from utils.chat_utils import get_embeddings, get_final_prompt, get_llm_response, get_question_embedding, chunk_text_with_tiktoken, chunk_uploded_file, store_in_db, get_relevant_chunks, append_qa_to_history

# Main chat interface
st.title("Chat with your PDFs")

if not st.session_state["uploaded_files"]:
    st.markdown("Session state not working")

#st.session_state.uploaded_files =[]
st.session_state.chat_history = []
for message in st.session_state.chat_history:
    with st.chat_message("user" if message["role"] == "user" else "assistant"):
        st.markdown(message["content"])



# Get user_question
user_query = st.chat_input("Ask a question about your documents...")

if user_query:
    # Add user message to chat history
    st.session_state.chat_history.append({"role": "user", "content": user_query})

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate and display response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        if not st.session_state["uploaded_files"]:
            response = "Please upload and process PDF documents first."
        else:
            with st.spinner("Thinking..."):
                # Get query embedding
                query_embedding = get_question_embedding(user_question= user_query)

                text_docs =[]
                #chunked_text =[]
                for file in st.session_state["uploaded_files"]:
                    text_docs.extend(chunk_uploded_file(file))
                
                chunked_text = chunk_text_with_tiktoken(text_docs)

                store_in_db(embeddings=get_embeddings(chunked_text), chunks = chunked_text)

                relevant_chunks = get_relevant_chunks(query_embedding=query_embedding)

                llm_response = get_llm_response(user_query, relevant_chunks, st.session_state.chat_history)

                append_qa_to_history(llm_response=llm_response, user_question= user_query)



        # Display response
        #message_placeholder.markdown(response)

        # Add assistant response to chat history
        st.session_state.chat_history.append(
            {"role": "assistant", "content": response}
        )
