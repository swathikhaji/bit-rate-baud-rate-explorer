
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Bit Rate and Baud Rate Explorer",
    page_icon="📡",
    layout="centered"
)

st.title("📡 Bit Rate and Baud Rate Explorer")
st.write("Computer Networks Mini Project")

st.divider()

# Bit Rate Calculator
st.header("Bit Rate Calculator")
st.write("Enter the values below to calculate the bit rate.")

baud_rate = st.number_input(
    "Baud Rate (symbols per second)",
    min_value=1,
    value=1000,
    step=100
)

bits_per_symbol = st.selectbox(
    "Bits per Symbol",
    options=[1, 2, 3, 4, 5, 6, 7, 8]
)

if st.button("Calculate Bit Rate"):
    bit_rate = baud_rate * bits_per_symbol

    st.subheader("Calculation")

    st.latex(
        r"\text{Bit Rate} = \text{Baud Rate} \times \text{Bits per Symbol}"
    )

    st.write(
        f"{baud_rate} × {bits_per_symbol} = {bit_rate} bps"
    )

    st.success(f"Calculated Bit Rate: {bit_rate:,} bps")

    st.metric(
        "Bit Rate in Kilobits per Second",
        f"{bit_rate / 1000:.2f} kbps"
    )

st.caption("Formula: Bit Rate = Baud Rate × Bits per Symbol")

st.divider()

# Bit Rate vs Baud Rate Graph
st.header("📊 Bit Rate vs. Baud Rate")

st.write(
    "Explore how bit rate changes with baud rate "
    "for different bits-per-symbol values."
)

# Generate baud rate values from 0 to 5000
baud_rates = np.linspace(0, 5000, 100)

fig, ax = plt.subplots()

# Plot bit rate for bits per symbol from 1 to 8
for bps in range(1, 9):
    bit_rates = baud_rates * bps

    if bps == bits_per_symbol:
        ax.plot(
            baud_rates,
            bit_rates,
            linewidth=3,
            label=f"{bps} bit(s) per symbol (selected)"
        )
    else:
        ax.plot(
            baud_rates,
            bit_rates,
            alpha=0.45,
            label=f"{bps} bit(s) per symbol"
        )

ax.set_title("Bit Rate vs. Baud Rate")
ax.set_xlabel("Baud Rate (symbols per second)")
ax.set_ylabel("Bit Rate (bits per second)")
ax.grid(True)
ax.legend(fontsize=8)

st.pyplot(fig)
plt.close(fig)

st.caption(
    "Bit Rate = Baud Rate × Bits per Symbol. "
    "The highlighted line represents your selected bits-per-symbol value."
)
