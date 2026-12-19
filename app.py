import streamlit as st
from decimal import Decimal, ROUND_HALF_UP

def round_half_up(d):
    return int(Decimal(str(d)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

st.title("TDS Calculator")
st.write("To find TDS and final amount to pay")

# Inputs (replaces input())
a = st.number_input("TDS %", min_value=0, value=10, step=1)
b = st.number_input("Enter the Basic amount", min_value=0, value=0, step=1)
has_gst = st.radio("Is 18% GST applicable?", ("No", "Yes"))

# Calculate when button is clicked
if st.button("Calculate"):
    if has_gst == "Yes":
        gst = round_half_up(b * 0.18)
        c = b + gst
        st.info(f"**Net amount (with 18% GST):** Rs. {int(c)}")
    else:
        c = b
        st.info(f"**Net amount (without GST):** Rs. {int(c)}")

    d = b * (a / 100)
    e = round_half_up(d)
    f = c - e

    st.success(f"**Amount of TDS @ {a}%:** Rs. {e}")
    st.success(f"**Amount to pay:** Rs. {f}")
