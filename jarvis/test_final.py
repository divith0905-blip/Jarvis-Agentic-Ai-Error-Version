from google import genai
from google.genai import types

key = "AIzaSyBpAa649tMDuL3DrJwMLXAwtAMmy9hyOgc"
client = genai.Client(api_key=key)

print("Testing models/gemini-2.5-flash...")
try:
    r = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=[types.Content(role="user", parts=[types.Part(text="Say: Jarvis is online")])],
        config=types.GenerateContentConfig(max_output_tokens=50),
    )
    print(f"Response object: {r}")
    print(f"Response type: {type(r)}")
    print(f"Response text: {r.text}")
    print(f"Response candidates: {r.candidates}")
    if r.candidates:
        print(f"First candidate: {r.candidates[0]}")
        print(f"Content: {r.candidates[0].content}")
        print(f"Parts: {r.candidates[0].content.parts}")
        if r.candidates[0].content.parts:
            print(f"First part text: {r.candidates[0].content.parts[0].text}")
    print("\n✓✓✓ SUCCESS! Jarvis is ONLINE!")
except Exception as e:
    print(f"✗ Error: {e}")
