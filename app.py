import streamlit as st
from src.post_generator import generate_post

# NLP for social media post generation
# Takes as input: a text, a link or an image and generates a social media post
# The user can select the platform (LinkedIn, Twitter, Instagram)

st.set_page_config(page_title="Internship Task", page_icon="📝", layout="wide")

st.header("Social Media Post Generator")

st.divider()
st.subheader("Input")
input_type = st.selectbox("Input Type:", ["Text", "Link", "Image"], key="input_type", placeholder="Select input type...", index=None)
if input_type == "Text":
    user_input = st.text_area("Enter text to generate social media post", key="input_text")
elif input_type == "Link":
    user_input = st.text_input("Enter link to generate social media post", key="input_link")
elif input_type == "Image":
    user_input = st.file_uploader("Upload image to generate social media post", type=["png", "jpg", "jpeg"], key="input_image")

platform = st.selectbox("Platform:", ["LinkedIn", "Twitter", "Instagram"], key="platform", placeholder="Select platform...", index=None)
generate_button = st.button("Generate Post", key="generate_button")

st.divider()
st.subheader("Output")
output_container = st.container(border=True) # a container for the output
with output_container:
    if generate_button and user_input and platform and input_type: # if input is provided and button is clicked
        if input_type == "Image":
            final_response = generate_post(user_input, platform, input_type)
        else:
            final_response = generate_post(user_input, platform, input_type)
        st.markdown("**Generated Social Media Post:**")
        st.markdown(final_response)