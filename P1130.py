# 串流 pip install google-genai
from google import genai

api_key = open("key.txt").read().strip()

client = genai.Client(api_key=api_key)

print("+------------------------------+")
print("|+Gemini AI                    +|")
print("|+自由提問，打x，就離開         +|")
print("|+         健行資工張詠竣       +|")
print("+------------------------------+")

while True:
    I = input("阿二哥1說: ")
    if I == 'x':
        break

    stream = client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents=[I]
    )

    for i in stream:
        print(i.text, end="", flush=True)

    print()
