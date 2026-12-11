from google import genai

client = genai.Client()
reponse = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explique ce qu'est une API en une phrase."
)
print(reponse.text)