from google import genai
 
client = genai.Client(api_key="AIzaSyA107RZdPTGB9qXC-_4kJntH2Vv_IgtQPU")
 
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain streamlit in simple terms"
)
 
print(response.text)