# Import necessary libraries
import streamlit as st
from llm_analyzer import analyze_article

# Configure page settings - MUST BE FIRST STREAMLIT COMMAND
st.set_page_config(
    page_title="AI Fake News Detector",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #1E3A8A;
    }
    .stButton>button {
        color: white;
        background-color: #2563EB;
        border-radius: 8px;
    }
    .stTextArea>div>div>textarea {
        border-radius: 8px;
    }
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.title('🕵️ AI Fake News Detector')
st.markdown("### Detect Misinformation using Advanced AI")

# Sidebar for Navigation and Info
with st.sidebar:
    st.header("How it works")
    st.info(
        """
        This tool uses **Advanced AI (LLM)** via OpenRouter to analyze news articles.
        
        It checks for:
        - 📉 Credibility Score
        - 🏷️ Classification (Reliable/Satire/Fake)
        - 📝 Key Facts & Summary
        """
    )
    st.markdown("---")
    st.markdown("Built for Students to verify information.")
    st.markdown("Powered by OpenRouter (Free Tier)")

# --- Main Interface ---

col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_area("Paste the news article or title here:", height=200, help="Enter the full text for best results.")

    if st.button("Analyze Credibility", type="primary"):
        if not user_input:
            st.warning("Please enter some text to analyze.")
        elif len(user_input.strip()) < 20: # Basic length check
             st.warning("Please enter a bit more text for a valid analysis.")
        else:
            with st.spinner("Analyzing with AI..."):
                # LLM Analysis
                llm_result = analyze_article(user_input)

            # Display Results
            st.markdown("## Analysis Results")
            
            # Error checking for LLM
            if "error" in llm_result:
                st.error(llm_result["error"])
            else:
                 # Check if llm_result is a string (raw text) or dictionary (json)
                if isinstance(llm_result, str):
                     st.write(llm_result) # Fallback if parsing failed
                else:
                    # Metrics Row
                    m1, m2 = st.columns(2)
                    with m1:
                        st.metric("Credibility Score", f"{llm_result.get('credibility_score', 'N/A')}/100")
                    with m2:
                        st.metric("AI Classification", llm_result.get('classification', 'N/A'))

                    st.markdown("### 📝 Summary")
                    st.info(llm_result.get('summary', 'No summary available.'))

                    st.markdown("### 🔑 Key Facts")
                    for fact in llm_result.get('key_facts', []):
                         st.markdown(f"- {fact}")

                    with st.expander("See Analysis Reasoning"):
                        st.write(llm_result.get('reasoning', 'No reasoning provided.'))

with col2:
    st.markdown("### Recent Trends")
    st.write("Trending topics in misinformation:")
    st.caption("1. Election security rumors")
    st.caption("2. AI-generated celebrity images")
    st.caption("3. Health-related myths")
    st.caption("4. Cryptocurrency scams")

# Footer
st.markdown("---")
st.markdown("*Disclaimer: AI models can make mistakes. Always verify important information from multiple sources.*")
