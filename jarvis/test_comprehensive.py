"""
Comprehensive Gemini API test — tries everything.
"""

key = "AIzaSyBpAa649tMDuL3DrJwMLXAwtAMmy9hyOgc"

print("=" * 60)
print("GEMINI API COMPREHENSIVE TEST")
print("=" * 60)

# Test 1: List available models
print("\n[1] Listing available models...")
try:
    from google import genai
    client = genai.Client(api_key=key)
    models = client.models.list()
    print(f"✓ Found {len(list(models))} models:")
    for m in client.models.list():
        print(f"  - {m.name}")
except Exception as e:
    print(f"✗ Failed to list models: {e}")

# Test 2: Try generating content with each model
print("\n[2] Testing content generation...")
from google.genai import types

models_to_try = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest", 
    "gemini-1.5-pro",
    "gemini-1.5-pro-latest",
    "gemini-pro",
    "models/gemini-1.5-flash",
    "models/gemini-1.5-pro",
]

for model in models_to_try:
    try:
        r = client.models.generate_content(
            model=model,
            contents=[types.Content(role="user", parts=[types.Part(text="say: test")])],
            config=types.GenerateContentConfig(max_output_tokens=10),
        )
        print(f"✓ {model} — WORKS! Response: {r.text.strip()}")
        print(f"\n✓✓✓ SUCCESS! Use this model: {model}")
        break
    except Exception as e:
        err = str(e)
        if "NOT_FOUND" in err or "404" in err:
            print(f"✗ {model} — not found")
        elif "PERMISSION_DENIED" in err or "403" in err:
            print(f"✗ {model} — permission denied (API not enabled yet)")
        else:
            print(f"✗ {model} — {err[:100]}")

print("\n" + "=" * 60)
print("If all models failed, wait 2 minutes and run this again.")
print("The API was just enabled and needs time to propagate.")
print("=" * 60)
