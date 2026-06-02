# Gemini API Key Setup — COMPLETE GUIDE

Your API key `AIzaSyBpAa649tMDuL3DrJwMLXAwtAMmy9hyOgc` is **valid** but the **Gemini API is not enabled** for it.

## Fix this in 2 minutes:

### Option 1: Use AI Studio (Easiest — Recommended)

1. Go to **[aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)**
2. **Delete** your current key (the one that says "Default Gemini API Key")
3. Click **"Create API key"**
4. When it asks "Select a Google Cloud project":
   - Click **"Create a new project"**
   - Give it any name (e.g., "Jarvis AI")
   - Click **Create**
5. Copy the **new** API key
6. Paste it into the Jarvis UI (the yellow banner) and click **ACTIVATE**

### Option 2: Enable the API manually

1. Go to **[console.cloud.google.com/apis/library/generativelanguage.googleapis.com](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com)**
2. Select the project `429782633080` (the one your current key is linked to)
3. Click **"ENABLE"**
4. Wait 1-2 minutes for it to activate
5. Refresh Jarvis and try again

---

## Why this happened:

When you created the API key, you selected an **existing Google Cloud project** that doesn't have the Gemini API enabled. AI Studio keys created with **new projects** have it enabled automatically.

---

## Quick test after fixing:

Once you have a new key, test it here:
```
python test_models.py
```

You should see:
```
✓ gemini-1.5-flash — WORKS — response: ok
```

Then paste the key into Jarvis UI and click ACTIVATE.
