# app.py

import streamlit as st
import time
from network.server import start_server  # We'll modify slightly
from network.client import intercept_message
from cryptoanalysis.detect_and_crack import detect_and_crack

st.set_page_config(page_title="Cryptanalysis Interceptor", layout="centered")
st.title("🔍 Cryptanalysis of Intercepted Communications")
st.markdown("**P1-C2 Mini-Project** | Automatic Classical Cipher Breaking")

st.divider()

# Sidebar for controls
with st.sidebar:
    st.header("Controls")
    if st.button("🚀 Intercept New Message", use_container_width=True):
        with st.spinner("Connecting to network... intercepting encrypted traffic..."):
            time.sleep(2)  # Simulate network delay
            try:
                cipher_name, ciphertext = intercept_message()
                st.session_state.ciphertext = ciphertext
                st.session_state.cipher_name = cipher_name
                st.success("Interception successful!")
            except Exception as e:
                st.error(f"Failed: {e}\nRun the server first: python -m network.server")

    st.divider()
    if st.button("🧨 Run Full Cryptanalysis", type="primary", use_container_width=True):
        if "ciphertext" not in st.session_state:
            st.warning("First intercept a message!")
        else:
            st.session_state.running = True

# Main area
col1, col2 = st.columns(2)

with col1:
    st.subheader("Intercepted Ciphertext")
    if "ciphertext" in st.session_state:
        st.code(st.session_state.ciphertext, language="text")
        st.caption(f"Length: {len(st.session_state.ciphertext)} characters")
    else:
        st.info("No message intercepted yet. Click button in sidebar.")

with col2:
    st.subheader("Known Cipher (for testing only)")
    if "cipher_name" in st.session_state:
        st.info(f"**{st.session_state.cipher_name}** (hidden in real attack)")
    else:
        st.caption("Unknown in blind analysis")

st.divider()

# Analysis section
if "running" in st.session_state and st.session_state.running:
    st.subheader("🔄 Running Automatic Cryptanalysis...")
    
    placeholder = st.empty()
    progress_bar = st.progress(0)
    
    with placeholder.container():
        st.info("Trying Caesar cipher...")
        time.sleep(1)
        progress_bar.progress(25)
        
        st.info("Trying Affine cipher...")
        time.sleep(1)
        progress_bar.progress(50)
        
        st.info("Trying Transposition cipher...")
        time.sleep(2)
        progress_bar.progress(100)
    
    # Run the actual analysis
    result = detect_and_crack(st.session_state.ciphertext)
    
    progress_bar.empty()
    placeholder.empty()
    
    st.success("Cryptanalysis Complete!")
    
    # Results display
    st.subheader("🎯 Result")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Detected Cipher", result["cipher"])
        st.metric("Confidence", result["confidence"])
    with col_b:
        st.metric("Key Length", result.get("key_length", "N/A"))
        st.metric("Score (lower = better)", f"{result['score']:.2f}")
    
    if "key" in result and result["key"]:
        st.info(f"**Recovered Key:** `{result['key']}`")
    
    st.subheader("Recovered Plaintext")
    st.text_area("Plaintext", result["plaintext"], height=200)
    
    # Clean up
    del st.session_state.running

# Footer
st.divider()
st.caption("Built with Python • Streamlit • Classical Cryptanalysis Techniques")
st.caption("Caesar | Affine | Playfair | Columnar Transposition")