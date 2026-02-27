import streamlit as st
 
st.set_page_config(page_title="Layout Demo", layout="wide")
 
st.title("📐 Streamlit Layout Components Demo")
 
# ==========================================
# 1️⃣ st.columns() – Equal Width Columns
# ==========================================
st.header("1️⃣ Equal Width Columns")
 
col1, col2 = st.columns(2)
 
with col1:
    st.subheader("Column 1")
    st.button("Button 1")
 
with col2:
    st.subheader("Column 2")
    st.button("Button 2")
 
st.divider()
 
# ==========================================
# 2️⃣ Column Width Ratios
# ==========================================
st.header("2️⃣ Column Width Ratios Example")
 
col1, col2, col3 = st.columns([2, 1, 3])
 
with col1:
    st.info("Column 1 (2x width)")
 
with col2:
    st.warning("Column 2 (1x width)")
 
with col3:
    st.success("Column 3 (3x width)")
 
st.divider()
 
# ==========================================
# 3️⃣ st.container() – Grouping Elements
# ==========================================
st.header("3️⃣ Container Example")
 
with st.container():
    st.subheader("Student Information Section")
    name = st.text_input("Enter Name")
    age = st.slider("Select Age", 10, 60, 20)
    st.write("Preview:", name, "-", age)
 
st.divider()
 
# ==========================================
# 4️⃣ st.expander() – Collapsible Section
# ==========================================
st.header("4️⃣ Expander Example")
 
with st.expander("Click to View More Details"):
    st.write("This content is hidden by default.")
    st.write("It expands only when clicked.")
    st.checkbox("Accept Terms & Conditions")
 
st.divider()
 
st.success("All layout components demonstrated successfully!")
 