
import streamlit as st
from math import factorial

# 1. Application setup
st.set_page_config(page_title="Pairing Calculator", page_icon="🤝")

st.title("🤝 People Pairing Calculator")
st.write("Find the number of possible ways to divide people into pairs.")

st.divider()

# 2. Get input from the user
people = st.number_input(
    "Enter the total number of people:",
    min_value=2,
    value=10,
    step=2
)

# 3. Calculate button
if st.button("Calculate Pairings"):

    if people % 2 != 0:
        st.error("Please enter an even number of people.")

    else:
        # 4. Calculate number of pairs
        n = int(people) // 2

        # 5. Apply pairing formula
        possible_pairs = factorial(int(people)) // (
            (2 ** n) * factorial(n)
        )

        # 6. Display results
        st.success("Calculation completed!")

        st.metric("Possible pair arrangements", possible_pairs)

        st.write("Total people:", int(people))
        st.write("Number of pairs:", n)

        # 7. Display mathematical formula
        st.subheader("Mathematical working")

        st.latex(r"\frac{(2n)!}{2^n \times n!}")

        st.write("Your result is calculated using the pairing formula.")
