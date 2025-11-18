import streamlit as st
import json
import os
from datetime import datetime

DATA_FILE = "/app-data/todos.json"

# Ensure folder exists
os.makedirs("/app-data", exist_ok=True)

# Load todos
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        todos = json.load(f)
else:
    todos = []

st.title("Enhanced TODO App")

st.subheader("Add a new TODO")

new_todo = st.text_input("Task description")
due_date = st.date_input("Due date")

if st.button("Add"):
    if new_todo:
        todos.append({
            "task": new_todo,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "due": due_date.strftime("%Y-%m-%d")
        })
        with open(DATA_FILE, "w") as f:
            json.dump(todos, f, indent=4)
        st.rerun()

st.subheader("Your TODOs:")

for i, t in enumerate(todos):
    st.write(f"### {t['task']}")
    st.write(f"📅 Created: {t['created']}")
    st.write(f"⏳ Due: {t['due']}")

    if st.button(f"Delete {i}"):
        todos.pop(i)
        with open(DATA_FILE, "w") as f:
            json.dump(todos, f, indent=4)
        st.rerun()

    st.markdown("---")
