import streamlit as st
import requests 

st.title("currency exchange program")

amt = st.number_input("enter in INR",min_value=1)

exc_curr=st.selectbox("select other currency",[
    "USD", "EUR", "GBP", "JPY", "CNY", "INR", "CAD", "AUD", "CHF", "RUB",
    "BRL", "ZAR", "MXN", "KRW", "SAR", "ARS", "BDT", "EGP", "IDR", "MYR",
    "NGN", "PKR", "PHP", "SGD", "THB", "TRY", "UAH", "AED", "VND", "NOK",
    "SEK", "DKK", "PLN", "ILS", "NZD", "CLP", "COP", "CZK", "HUF", "RON",
    "KES", "GHS", "LKR", "NPR", "IQD", "IRR", "QAR", "KWD", "OMR"
])

if st.button("exchange now"):
    url="https://api.exchangerate-api.com/v4/latest/INR"
    response= requests.get(url)

    if response.status_code == 200:
        data=response.json()
        rate=data["rates"][exc_curr]
        converted= rate*amt 
        st.write(f"{amt} INR = {converted:.2f} {exc_curr}")
    else:
        st.text("exchange failed")