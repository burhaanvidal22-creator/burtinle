import streamlit as st
from collections import deque

# Initialize the queue in session state
if "queue" not in st.session_state:
    st.session_state.queue = deque()

st.title("Queue Implementation Example")

# Operation Selection
operation = st.radio("Choose an operation", ("Enqueue", "Dequeue", "View Queue"))

if operation == "Enqueue":
    # Enqueue operation
    new_element = st.text_input("Enter a value to enqueue")
    if st.button("Enqueue"):
        if new_element:
            st.session_state.queue.append(new_element)
            st.success(f"'{new_element}' added to the queue")
        else:
            st.warning("Please enter a value to enqueue.")

elif operation == "Dequeue":
    # Dequeue operation
    if st.button("Dequeue"):
        if st.session_state.queue:
            removed_element = st.session_state.queue.popleft()
            st.success(f"'{removed_element}' removed from the queue")
        else:
            st.warning("Queue is empty. Cannot dequeue.")

elif operation == "View Queue":
    # View Queue operation
    if st.session_state.queue:
        st.subheader("Queue State")
        st.write(list(st.session_state.queue))
    else:
        st.info("The queue is currently empty.")