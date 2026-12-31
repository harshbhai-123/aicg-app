import streamlit as st
from google import genai

# "gemini-flash-latest" points to Google's current Flash model
MODEL = "gemini-flash-latest"

st.set_page_config(page_title="AI Caption Generator")
st.title("AI Caption Generator")
st.write("Describe your post and get three captions with hashtags.")

topic = st.text_area("What is your post about?", max_chars=500)
platform = st.selectbox("Platform", ["Instagram", "Facebook", "LinkedIn", "X", "YouTube"])
tone = st.selectbox("Tone", ["Fun", "Professional", "Inspirational", "Romantic", "Simple"])
language = st.selectbox("Language", ["English", "Hindi", "Hinglish"])

if st.button("Generate captions"):
    if not topic.strip():
        st.warning("Type what your post is about first.")
    else:
        prompt = (
            f"Write 3 different {tone} captions for {platform} in {language}, "
            f"each with a few relevant hashtags. Number them. Post topic: {topic}"
        )
        try:
            client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
            with st.spinner("Writing captions..."):
                response = client.models.generate_content(model=MODEL, contents=prompt)
            # st.code shows a copy button
            st.code(response.text, language=None, wrap_lines=True)
        except Exception as error:
            st.error(f"Could not create captions: {type(error).__name__}. "
                     "Check your API key, or try again later.")
