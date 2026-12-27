
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Streamlit page configuration
st.set_page_config(
    page_title="AI Notes Generator",
    page_icon="📚",
    layout="centered"
)

# Initialize LLM
@st.cache_resource
def load_model():
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.6
    )

model = load_model()
parser = StrOutputParser()

# Prompt template
prompts = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a teacher who makes notes from a paragraph.

        Instructions:
        - Each line should contain approximately 20 words.
        - Make 5 to 6 lines from the given paragraph.
        - Keep every line separate with one blank line between lines.
        - At the end, provide 2 or 3 important keywords.
        """
    ),
    (
        "human",
        "Paragraph: {topic}"
    )
])

# UI
st.title("📚 AI Notes Generator")
st.write("Convert long paragraphs into short, easy-to-understand notes using AI.")

st.divider()

# Input section
st.subheader("Enter Your Paragraph")

paragraph = st.text_area(
    "Paste your paragraph here:",
    height=220,
    placeholder="Enter your paragraph here..."
)

# Generate button
if st.button("✨ Generate Notes", use_container_width=True):

    if not paragraph.strip():
        st.warning("Please enter a paragraph first.")

    else:
        try:
            with st.spinner("Generating your notes..."):

                final_prompt = prompts.invoke({
                    "topic": paragraph
                })

                response = model.invoke(final_prompt)

                final_output = parser.invoke(response)

            st.success("Your notes are ready!")

            st.subheader("📝 Generated Notes")
            st.markdown(final_output)

            st.download_button(
                label="📥 Download Notes",
                data=final_output,
                file_name="AI_Notes.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption("Built with Python, LangChain, Groq and Streamlit")
