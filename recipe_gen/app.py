import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load your OPENAI_API_KEY from .env
load_dotenv()
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("Recipe Generator")
st.write("Enter the ingredients you have and, optionally, any to exclude. Pick how many recipes you want.")

ingredients = st.text_input("Ingredients you have (comma separated):")
num_recipes = st.slider("Number of recipes to generate", min_value=1, max_value=5, value=3)
exclusions = st.text_input("Ingredients to exclude (optional, comma separated):")

if st.button("Generate Recipes"):
    with st.spinner("Generating recipes..."):
        prompt = (
            f"You are a helpful recipe assistant. Given these ingredients: {ingredients}.\n"
            f"Please provide {num_recipes} recipes. For each recipe, include:\n"
            f"- Title\n- Ingredients (bullet list)\n- Steps (numbered list)\n"
            f"At the end, list missing ingredients as a bullet point shopping list.\n"
            f"Do not include: {exclusions}."
        )
        try:
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}]
            )
            output = response.choices[0].message.content
            st.markdown("### Recipes")
            st.markdown(output)
        except Exception as e:
            st.error(f"Error generating recipes: {e}")
