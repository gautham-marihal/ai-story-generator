import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv
import base64

load_dotenv()
client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title='AI Story Generator', page_icon= '📚', layout = 'wide')

def generate_story(story_prompt, age_group):
    system_prompt = f"""
You are a creative children's story writter.
Write a short story suitable for {age_group} students.
The story should be fun, engaging and should have a moral value to it.
The story must be in 200-300 words"""

    response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt},

                    {
                        "role": "user",
                        "content": story_prompt
                                        }
                ],
                temperature=0.7
    )
    return response.choices[0].message.content

def generate_image(prompt):
    try:
        response = client.responses.create(
            model="gpt-5.6",
            input=f"Childern's book illustration, {prompt}, colourful, friendly",
            tools=[{"type": "image_generation"}],
        )

        image_data = [
            output.result
            for output in response.output
            if output.type == "image_generation_call"
        ]

        if not image_data:
            st.error("Image generation failed")
            return None

        image_base64 = image_data[0]
        image_bytes = base64.b64decode(image_base64)

        return image_bytes

    except Exception as e:
        st.error(f"Image generation error: {e}")
        st.error(f"Error {e}")
        return None

def main():
    st.title("📚 AI Storybook Generator")
    st.write("Create personalised AI generated stories with illustrations!!!")

    col1, col2 = st.columns(2)

    with col1:
        story_prompt = st.text_area("What would like your story to be about? ",
                                    placeholder= "Example: A brave rabbit who lerans the value of teamwork.")

    with col2:
        age_group = st.selectbox("Select age group: ", ['Elementary (6-10)','Middle School (11-13)', 'High School (14-18)'])

    if st.button("✨ Generate Story"):
        if not story_prompt:
            st.warning("Please enter story prompt...")
            return
        
        with st.spinner("Generating your story"):
            story = generate_story(story_prompt, age_group)

        st.markdown("## 📖 Your Story")
        st.markdown(story)

        first_sentence = story.split('.')[0]

        st.markdown('## 🎨 Illustration')
        with st.spinner("Generating Illustration ..."):
            image_url = generate_image(first_sentence)

        if image_url:
            st.image(image_url, width= 600)
        else:
            st.info("Illustration could not generate.")


if __name__ == "__main__":
    main()