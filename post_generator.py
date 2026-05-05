import requests
import random
from google import genai

# ─── CONFIG (will come from GitHub Secrets as env vars) ───
import os
GEMINI_API_KEY = "AIzaSyCCkSmAr587n_G6GiFrOx53pngoy8t-Bzc"
LINKEDIN_TOKEN = ""
LINKEDIN_URN   = ""
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() == "true"

gemini_client = genai.Client(api_key=GEMINI_API_KEY)

# ─── TEMPLATES ───────────────────────────────────────────
TOPICS = [
    "Python productivity tips for developers",
    "How to stay consistent in your developer journey",
    "Why clean code matters in team projects",
    "Lessons learned from building side projects",
    "How to network effectively as a developer",
]

TEMPLATE = """
Write a LinkedIn post about: "{topic}"

Rules:
- Start with a strong hook (1 line)
- Use 3-5 short bullet points with emojis
- End with a question to boost engagement
- Max 200 words
- Professional but friendly tone
- NO hashtags (I'll add them separately)

Only return the post text, nothing else.
"""

# ─── GENERATE POST WITH GEMINI ────────────────────────────
def generate_post():
    topic = random.choice(TOPICS)
    prompt = TEMPLATE.format(topic=topic)

    res = gemini_client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[{"parts": [{"text": prompt}]}]
    )

    print(f"✅ Gemini response status: {res.text}")
    # print(f"✅ Gemini response status: {res.status_code}")
    post = res.text
    
    # Add hashtags
    hashtags = "\n\n#Developer #Tech #LinkedIn #Coding #Growth"
    return post.strip() + hashtags

# ─── POST TO LINKEDIN ─────────────────────────────────────
def post_to_linkedin(content):
    body = {
        "author": f"urn:li:person:{LINKEDIN_URN}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": content},
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "CONNECTIONS"
            # "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }

    res = requests.post(
        "https://api.linkedin.com/v2/ugcPosts",
        headers={
            "Authorization": f"Bearer {LINKEDIN_TOKEN}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        },
        json=body
    )

    if res.status_code == 201:
        print("✅ Posted successfully! ID:", res.json().get("id"))
    else:
        print("❌ Error:", res.status_code, res.text)

# ─── MAIN ─────────────────────────────────────────────────
if __name__ == "__main__":
    print("Generating post...")
    content = generate_post()
    print("\n--- Generated Post ---\n", content)

    if DRY_RUN :
        print("Dry run mode - not posting to linkedin.")
    else:
        print("\nPosting to LinkedIn...")
        post_to_linkedin(content)