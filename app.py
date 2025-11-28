# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 14:59:50 2025

@author: USMAN
"""

## Calculator using Streamlit

import streamlit as st

# --- Configuration and Styling ---
st.set_page_config(
    page_title="Simple Streamlit Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Basic Streamlit Calculator")
st.markdown("Use this simple interface to perform standard arithmetic operations.")
st.divider()

# --- Input Fields ---
col1, col2 = st.columns(2)

with col1:
    # Get the first number input. Set step to 1 to hint at integer/simple number input.
    num1 = st.number_input(
        "First Number",
        key="num1",
        value=0.0,
        format="%f" # Allow floating point numbers
    )

with col2:
    # Get the second number input
    num2 = st.number_input(
        "Second Number",
        key="num2",
        value=0.0,
        format="%f"
    )

# --- Operation Selector ---
operation = st.selectbox(
    "Select Operation",
    ('Add (+)', 'Subtract (-)', 'Multiply (*)', 'Divide (/)')
)

# --- Calculation Logic ---
result = None
error_message = None

if st.button("Calculate Result", type="primary"):
    try:
        if operation == 'Add (+)':
            result = num1 + num2
        elif operation == 'Subtract (-)':
            result = num1 - num2
        elif operation == 'Multiply (*)':
            result = num1 * num2
        elif operation == 'Divide (/)' and num2 != 0:
            result = num1 / num2
        elif operation == 'Divide (/)' and num2 == 0:
            error_message = "Error: Cannot divide by zero."
        
    except Exception as e:
        error_message = f"An unexpected error occurred: {e}"

# --- Output Display ---
st.divider()

if error_message:
    # Display error message if calculation failed
    st.error(error_message)
elif result is not None:
    # Display the result using a Streamlit metric
    st.metric(label="Calculated Result", value=f"{result:,.4f}")
    st.balloons() # Add a little celebration for a successful calculation
else:
    # Initial state hint
    st.info("Enter two numbers and click 'Calculate Result' to see the answer.")

# --- Footer ---
st.caption("Application powered by Streamlit.")
