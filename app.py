import streamlit as st
import concurrent.futures
from datetime import datetime
from dotenv import load_dotenv
from providers import PROVIDERS

load_dotenv()

st.set_page_config(
    page_title="Prompt Battle Arena",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Session State ----------
if "history" not in st.session_state:
    st.session_state.history = []
if "votes" not in st.session_state:
    st.session_state.votes = {}  # {battle_id: {model: score}}

# ---------- Sidebar ----------
with st.sidebar:
    st.title("⚔️ Prompt Battle Arena")
    st.markdown("Compare free AI models side-by-side")
    
    st.divider()
    st.subheader("Select Models")
    
    selected_models = []
    for name in PROVIDERS.keys():
        if st.checkbox(name, value=True, key=f"check_{name}"):
            selected_models.append(name)
    
    st.divider()
    st.caption("Get free API keys:")
    st.markdown("- [Google AI Studio](https://aistudio.google.com/apikey)")
    st.markdown("- [Groq Console](https://console.groq.com/keys)")
    st.markdown("- [OpenRouter](https://openrouter.ai/keys)")

# ---------- Main UI ----------
st.title("⚔️ Prompt Battle Arena")
st.markdown("Send the **same prompt** to multiple free AI models and vote for the best answer.")

prompt = st.text_area(
    "Enter your prompt:",
    height=150,
    placeholder="Example: Explain quantum entanglement like I'm 12 years old..."
)

col1, col2 = st.columns([1, 4])
with col1:
    run_button = st.button("🚀 Battle!", type="primary", use_container_width=True)

# ---------- Run Battle ----------
if run_button:
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    elif not selected_models:
        st.warning("Please select at least one model.")
    else:
        with st.spinner("Models are fighting..."):
            results = {}
            
            def call_model(name):
                return name, PROVIDERS[name](prompt)
            
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(selected_models)) as executor:
                futures = [executor.submit(call_model, name) for name in selected_models]
                for future in concurrent.futures.as_completed(futures):
                    name, response = future.result()
                    results[name] = response
            
            # Save to history
            battle_id = datetime.now().strftime("%Y%m%d_%H%M%S")
            battle = {
                "id": battle_id,
                "prompt": prompt,
                "results": results,
                "timestamp": datetime.now().isoformat()
            }
            st.session_state.history.insert(0, battle)
            st.session_state.votes[battle_id] = {name: 0 for name in results.keys()}
            
            st.success("Battle finished!")

# ---------- Display Latest Results ----------
if st.session_state.history:
    latest = st.session_state.history[0]
    st.divider()
    st.subheader("🏆 Latest Battle Results")
    
    cols = st.columns(len(latest["results"]))
    
    for idx, (model_name, response) in enumerate(latest["results"].items()):
        with cols[idx]:
            st.markdown(f"### {model_name}")
            st.markdown(response)
            
            # Voting
            vote_key = f"vote_{latest['id']}_{model_name}"
            current_votes = st.session_state.votes[latest["id"]].get(model_name, 0)
            
            c1, c2, c3 = st.columns([1, 1, 2])
            with c1:
                if st.button("👍", key=f"up_{vote_key}"):
                    st.session_state.votes[latest["id"]][model_name] += 1
                    st.rerun()
            with c2:
                if st.button("👎", key=f"down_{vote_key}"):
                    st.session_state.votes[latest["id"]][model_name] -= 1
                    st.rerun()
            with c3:
                st.metric("Score", current_votes)

# ---------- History ----------
if len(st.session_state.history) > 1:
    st.divider()
    with st.expander("📜 Battle History", expanded=False):
        for battle in st.session_state.history[1:6]:  # show last 5 previous
            st.markdown(f"**{battle['timestamp'][:19]}**")
            st.caption(battle["prompt"][:120] + "...")
            st.markdown("---")

# ---------- Footer ----------
st.divider()
st.caption("Built with free models only • Gemini + Groq + OpenRouter • Made for GitHub portfolios")
