import google.generativeai as genai

key = "AIzaSyBpAa649tMDuL3DrJwMLXAwtAMmy9hyOgc"
genai.configure(api_key=key)

models_to_try = [
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-pro",
]

print("Testing with OLD google.generativeai package...")
for model_name in models_to_try:
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("say: ok")
        print(f"✓ {model_name} — WORKS — response: {response.text.strip()}")
        break
    except Exception as e:
        err = str(e)
        if "not found" in err.lower() or "404" in err:
            print(f"✗ {model_name} — not found")
        else:
            print(f"✗ {model_name} — error: {err[:150]}")
