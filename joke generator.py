import streamlit as hi
import requests
hi.title(" Random joke generator")
if hi.button("Get Jock"):
    url = "https://official-joke-api.appspot.com/random_joke"
    with hi.spinner("Fetching a funny joke..."):
        response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        hi.write("### Here's your joke:")
        hi.success(data["setup"])
        hi.info(data["punchline"])
    else:
        hi.error("failed to fetch joke.Try again!")

