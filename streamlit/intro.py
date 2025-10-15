import streamlit as st
#file uploader example
st.title("file uploader")

#file upload
uploaded_file = st.file_uploader("uploada CSV file",type=["csv"])

if uploaded_file:
    #read and display the file
    import pandes as pd
    data=pd.read_csv(uploaded_file)
    st.write("file cantents:")
    st.dataframe(data)

import streamlit as st
st.title ("list operations")

#initialize session from the list
if "numbers" not in st.session_state:
    st.session_state.numbers=[10,20,30,40,50,]

# display the list
st.write("curent list:", st.session_state.numbers)

#add a number 
num_to_add =st.number_input("enter a number to add to the list:",value=0)
if st.button("add number"):
    st.session_state.numbers.append(num_to_add)
    st.write("update list:",st.session_state.numbers)

#remove a number
num_to_remove =st.number_input("enter a number to remove from the list:",value=0, key="remove_input" )
if st.button("remove number"):
    if num_to_remove in st.session_state.numbers:
        st.session_state.numbers.remove(num_to_remove)
        st.write("updated list:", st.session_state.numbers)
    else:
        st.write("{num_to_remove} is not in the list. ")

        import streamlit as st

        st.title("stack operations")

        #initialize session state for the stack
        if "stack_lifo" not in st.session_state:
            st.session_state.stack_lifo =[]

            # display the stack
            st.write("current stack (lifo):",st.session_state.stack_lifo)

            # push an element
            push_element_lifo =st.text_input("enter an element to push onto the stack (lifo)"
                                             key="push_lifo")
            

            if st.button("push (lifo)",key="button_push_lifo"):
                st.session_state.stack-push_element_lifo.append(push_element_lifo)
                st.write("stack after push (lifo):")

                # pop an element
                if st._button("pop (lifo)",key="button_pop_fifo"):
                    if st.session_state.stack_fifo.pop(0)  #remove the first 
                    st.write(f"popped Elemet(FIFO):{popped_element}")
                else:
                    st.write ("Stack (FIFo)is empty .")
                    st.write("Stack now (FIFO):",st.session _state .stack_lifo)
