import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="To Do App", layout="wide")

st.title("📝 To Do Management System")

menu = st.sidebar.selectbox(
    "Choose Option",
    [
        "Add Task",
        "View Tasks",
        "Search Task",
        "Update Task",
        "Delete Task",
        "Filter By Status"
    ]
)

# ---------------- ADD TASK ---------------- #

if menu == "Add Task":

    st.header("Add New Task")

    task_id = st.number_input("Task ID", min_value=1, step=1)

    title = st.text_input("Title")

    description = st.text_area("Description")

    status = st.selectbox(
        "Status",
        ["pending", "completed"]
    )

    priority = st.selectbox(
        "Priority",
        ["high", "medium", "low"]
    )

    if st.button("Add Task"):

        payload = {
            "id": task_id,
            "title": title,
            "description": description,
            "status": status,
            "priority": priority
        }

        response = requests.post(
            f"{BASE_URL}/tasks",
            json=payload
        )

        if response.status_code == 200:
            st.success("Task Added Successfully")
            st.json(response.json())
        else:
            st.error("Failed to add task")


# ---------------- VIEW TASKS ---------------- #

elif menu == "View Tasks":

    st.header("All Tasks")

    if st.button("Load Tasks"):

        response = requests.get(
            f"{BASE_URL}/viewalltasks"
        )

        if response.status_code == 200:
            data = response.json()

            if data:
                st.dataframe(data)
            else:
                st.warning("No Tasks Found")


# ---------------- SEARCH TASK ---------------- #

elif menu == "Search Task":

    st.header("Search Task By ID")

    task_id = st.number_input(
        "Enter Task ID",
        min_value=1,
        step=1
    )

    if st.button("Search"):

        response = requests.get(
            f"{BASE_URL}/viewtask/{task_id}"
        )

        if response.status_code == 200:
            st.json(response.json())


# ---------------- UPDATE TASK ---------------- #

elif menu == "Update Task":

    st.header("Update Task")

    task_id = st.number_input(
        "Task ID",
        min_value=1,
        step=1
    )

    title = st.text_input("New Title")

    description = st.text_area("New Description")

    status = st.selectbox(
        "New Status",
        ["pending", "completed"]
    )

    priority = st.selectbox(
        "New Priority",
        ["high", "medium", "low"]
    )

    if st.button("Update"):

        payload = {
            "id": task_id,
            "title": title,
            "description": description,
            "status": status,
            "priority": priority
        }

        response = requests.put(
            f"{BASE_URL}/tasks/{task_id}",
            json=payload
        )

        if response.status_code == 200:
            st.success("Task Updated")
            st.json(response.json())
        else:
            st.error("Update Failed")


# ---------------- DELETE TASK ---------------- #

elif menu == "Delete Task":

    st.header("Delete Task")

    task_id = st.number_input(
        "Task ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        response = requests.delete(
            f"{BASE_URL}/deletetask/{task_id}"
        )

        if response.status_code == 200:
            st.success("Task Deleted")
            st.json(response.json())
        else:
            st.error("Delete Failed")


# ---------------- FILTER STATUS ---------------- #

elif menu == "Filter By Status":

    st.header("Filter Tasks")

    status = st.selectbox(
        "Select Status",
        ["pending", "completed"]
    )

    if st.button("Filter"):

        response = requests.get(
            f"{BASE_URL}/tasks/status/{status}"
        )

        if response.status_code == 200:

            data = response.json()

            if data:
                st.dataframe(data)
            else:
                st.warning("No Tasks Found")