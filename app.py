import streamlit as st
from groq import Groq

# ---------- AI SETUP ----------
client = Groq()

def call_llm(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content


def generate_story(genre, idea):
    prompt = f"""
You are a professional film story writer.

Generate a concise film story synopsis.

Genre: {genre}
Theme / Idea: {idea}

Output format:
Title:
Story Synopsis:
"""
    return call_llm(prompt)


def generate_script(story):
    prompt = f"""
You are a professional film scriptwriter.

Using the following story synopsis, generate a scene-wise script.

Story Synopsis:
{story}

Output format:
Scene 1:
Location:
Characters:
Action & Dialogue:
"""
    return call_llm(prompt)


def generate_characters(script):
    prompt = f"""
You are a film casting assistant.

From the following script, extract the main characters.

Script:
{script}

Output format:
Character Name:
Role in Story:
Personality Traits:
"""
    return call_llm(prompt)


def generate_locations_shots(script):
    prompt = f"""
You are a cinematography assistant.

Based on the following script, suggest filming locations and camera shots.

Script:
{script}

Output format:
Suggested Locations:
- Location name – reason

Shot Suggestions:
- Scene number – shot type – purpose
"""
    return call_llm(prompt)

# ---------- STREAMLIT UI ----------
st.set_page_config(page_title="Scriptoria", layout="centered")

st.title("🎬 Scriptoria")
st.subheader("Generative AI–Powered Film Pre-Production System")

st.divider()

# Session state
if "story" not in st.session_state:
    st.session_state.story = ""
if "script" not in st.session_state:
    st.session_state.script = ""
if "characters" not in st.session_state:
    st.session_state.characters = ""
if "locations_shots" not in st.session_state:
    st.session_state.locations_shots = ""

# -------- Story Generator --------
st.header("📝 Story Generator")

genre = st.text_input("Genre (e.g., Thriller, Romance)")
idea = st.text_area("Story idea / theme", height=120)

if st.button("Generate Story"):
    if genre and idea:
        with st.spinner("Generating story..."):
            st.session_state.story = generate_story(genre, idea)
        st.success("Story generated!")
    else:
        st.warning("Please enter both genre and story idea.")

if st.session_state.story:
    st.text_area("📖 Generated Story", st.session_state.story, height=220)
    st.divider()

    # -------- Script Generator --------
    st.header("🎬 Scene-wise Script Generator")

    if st.button("Generate Script"):
        with st.spinner("Generating script..."):
            st.session_state.script = generate_script(st.session_state.story)
        st.success("Script generated!")

if st.session_state.script:
    st.text_area("🎞️ Generated Script", st.session_state.script, height=320)
    st.divider()

    # -------- Character Breakdown --------
    st.header("👤 Character Breakdown")

    if st.button("Generate Characters"):
        with st.spinner("Analyzing characters..."):
            st.session_state.characters = generate_characters(st.session_state.script)
        st.success("Characters extracted!")

if st.session_state.characters:
    st.text_area("🎭 Characters", st.session_state.characters, height=250)
    st.divider()

    # -------- Location & Shot Suggestions --------
    st.header("📍 Locations & 🎥 Shot Suggestions")

    if st.button("Generate Locations & Shots"):
        with st.spinner("Planning cinematography..."):
            st.session_state.locations_shots = generate_locations_shots(
                st.session_state.script
            )
        st.success("Locations & shots generated!")

if st.session_state.locations_shots:
    st.text_area(
        "🎬 Pre-Production Suggestions",
        st.session_state.locations_shots,
        height=300
    )
