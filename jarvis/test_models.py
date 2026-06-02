from google import genai
from google.genai import types

key = "AIzaSyBpAa649tMDuL3DrJwMLXAwtAMmy9hyOgc"
client = genai.Client(api_key=key)

models_to_try = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro",
    "gemini-1.5-pro-latest",
    "gemini-pro",
    "gemini-flash",
]

print("Testing models...")
for model in models_to_try:
    try:
        r = client.models.generate_content(
            model=model,
            contents=[types.Content(role="user", parts=[types.Part(text="say: ok")])],
            config=types.GenerateContentConfig(max_output_tokens=5),
        )
        print(f"✓ {model} — WORKS — response: {r.text.strip()}")
        break
    except Exception as e:
        err = str(e)
        if "NOT_FOUND" in err:
            print(f"✗ {model} — not found")
        else:
            print(f"✗ {model} — error: {err[:100]}")
