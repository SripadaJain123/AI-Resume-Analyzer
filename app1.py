import google.generativeai as genai

genai.configure(api_key="AIzaSyBqypvau0FIqpnbETRxQR0o4AYWrY2Hva8")

for m in genai.list_models():
    print(m.name)