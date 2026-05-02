import streamlit as st
from pathlib import Path
import shutil
import os

# 📁 Base Path (change if needed)
BASE_PATH = Path.cwd()

# 🌐 Page Config
st.set_page_config(
    page_title="File Management System",
    page_icon="📁",
    layout="wide"
)

# 🎨 DARK THEME + CENTERED CARD CSS
st.markdown("""
<style>

/* 🌙 Full Dark Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
}

/* 📦 Center Card */
.block-container {
    max-width: 700px;
    margin: auto;
    margin-top: 50px;
    padding: 2rem;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
}

/* 🏷️ Title */
h1 {
    text-align: center;
    color: #ffffff;
}

/* 🔘 Buttons */
.stButton>button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

/* ✍️ Inputs */
input, textarea {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #334155 !important;
}

/* 📌 Sidebar */
section[data-testid="stSidebar"] {
    background-color: #020617;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* 📋 File Box */
.file-box {
    padding: 10px;
    background: #1e293b;
    color: white;
    border-radius: 10px;
    margin: 6px 0;
}

</style>
""", unsafe_allow_html=True)

# 🖼️ Logo + Header
st.markdown("""
<div style="text-align:center;">
    <img src="https://cdn-icons-png.flaticon.com/512/716/716784.png" width="90">
    <h1>File Management System</h1>
    <p style="color:gray;">Manage your files with style 🚀</p>
</div>
""", unsafe_allow_html=True)

# 📌 Sidebar Menu
menu = st.sidebar.radio("Select Operation", [
    "📂 Create Folder",
    "🗑️ Delete Folder",
    "📄 Create File",
    "📖 Read File",
    "✏️ Update File",
    "❌ Delete File",
    "📋 List Files"
])

# ✅ Safe Read Function
def safe_read_file(p):
    if not p.exists():
        return "❌ File does not exist"
    if p.is_dir():
        return "⚠️ This is a folder, not a file"
    try:
        return p.read_text(encoding="utf-8")
    except PermissionError:
        return "❌ Permission denied"
    except Exception as e:
        return str(e)

# ------------------ FEATURES ------------------

# 📂 Create Folder
if menu == "📂 Create Folder":
    name = st.text_input("Enter Folder Name")
    if st.button("Create Folder"):
        p = BASE_PATH / name
        if not p.exists():
            p.mkdir()
            st.success("✅ Folder created")
        else:
            st.warning("⚠️ Folder already exists")

# 🗑️ Delete Folder
elif menu == "🗑️ Delete Folder":
    name = st.text_input("Enter Folder Name")
    if st.button("Delete Folder"):
        p = BASE_PATH / name
        if p.exists():
            shutil.rmtree(p)
            st.success("🗑️ Folder deleted")
        else:
            st.error("❌ Folder not found")

# 📄 Create File
elif menu == "📄 Create File":
    name = st.text_input("Enter File Name (e.g., test.txt)")
    data = st.text_area("Write Content")
    if st.button("Create File"):
        p = BASE_PATH / name
        if not p.exists():
            p.write_text(data, encoding="utf-8")
            st.success("📄 File created")
        else:
            st.warning("⚠️ File already exists")

# 📖 Read File
elif menu == "📖 Read File":
    files = [f.name for f in BASE_PATH.glob("*") if f.is_file()]
    if files:
        selected_file = st.selectbox("Select File", files)
        if st.button("Read File"):
            p = BASE_PATH / selected_file
            st.code(safe_read_file(p))
    else:
        st.info("No files available")

# ✏️ Update File
elif menu == "✏️ Update File":
    files = [f.name for f in BASE_PATH.glob("*") if f.is_file()]
    if files:
        selected_file = st.selectbox("Select File", files)
        new_data = st.text_area("New Content")
        if st.button("Update File"):
            p = BASE_PATH / selected_file
            p.write_text(new_data, encoding="utf-8")
            st.success("✏️ File updated")
    else:
        st.info("No files available")

# ❌ Delete File
elif menu == "❌ Delete File":
    files = [f.name for f in BASE_PATH.glob("*") if f.is_file()]
    if files:
        selected_file = st.selectbox("Select File", files)
        if st.button("Delete File"):
            p = BASE_PATH / selected_file
            os.remove(p)
            st.success("❌ File deleted")
    else:
        st.info("No files available")

# 📋 List Files
elif menu == "📋 List Files":
    st.subheader("📁 Files in Directory")
    files = list(BASE_PATH.rglob("*"))
    if files:
        for f in files:
            st.markdown(
                f"<div class='file-box'>{f}</div>",
                unsafe_allow_html=True
            )
    else:
        st.info("No files found")