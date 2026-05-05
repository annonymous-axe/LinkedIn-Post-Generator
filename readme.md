Phase 1: Get Free AI API Key
Option A — Google Gemini (Recommended)

Go to https://aistudio.google.com
Click "Get API Key" → "Create API Key"
Copy and save it — completely free, no card needed

Option B — Groq (Fastest, also Free)

Go to https://console.groq.com
Sign up → Go to "API Keys" → "Create API Key"
Gives you Llama 3 / Mixtral for free


Phase 2: LinkedIn Developer Setup (Free)

Go to https://developer.linkedin.com
Create App → Fill name, logo, link to your LinkedIn page
Under "Products" tab → Request "Share on LinkedIn"
Under "Auth" tab → Note your Client ID and Client Secret
Add https://localhost:3000/callback as Redirect URI for now


⏳ Approval takes 1–3 days but it's free


Phase 3: Get LinkedIn Access Token (One-Time Setup)
Run token_helper.py once locally to get your token — save it in GitHub Secrets later.

Phase 4: The Main Script : post_generator.py

Phase 5: GitHub Actions (Free Scheduler)
Folder Structure
your-repo/
├── post_generator.py
├── requirements.txt        ← just "requests"
└── .github/
    └── workflows/
        └── auto_post.yml   ← the magic file

.github/workflows/auto_post.yml

```
name: Auto LinkedIn Post

on:
  schedule:
    # Runs every Monday, Wednesday, Friday at 9:00 AM IST (3:30 UTC)
    - cron: '30 3 * * 1,3,5'
  
  # Also lets you trigger it manually from GitHub UI
  workflow_dispatch:

jobs:
  post:
    runs-on: ubuntu-latest  # Free Linux runner

    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run post generator
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
          LINKEDIN_TOKEN: ${{ secrets.LINKEDIN_TOKEN }}
          LINKEDIN_URN:   ${{ secrets.LINKEDIN_URN }}
        run: python post_generator.py
```

Add Secrets to GitHub

Go to your GitHub repo → Settings → Secrets and Variables → Actions
Add these 3 secrets:

Secret NameValueGEMINI_API_KEYYour Gemini keyLINKEDIN_TOKENYour 60-day access tokenLINKEDIN_URNYour LinkedIn URN (the sub value)

⚠️ One Important Thing — Token Renewal
LinkedIn tokens expire every 60 days. Two free options:
Option 1 (Manual): Re-run token_helper.py every 50 days, update the GitHub Secret.
Option 2 (Semi-auto): Add this to your workflow — it emails you when token is about to expire:
yaml- name: Check token expiry warning
  run: echo "⚠️ Reminder - refresh your LinkedIn token if it's been 50+ days!"

✅ Final Checklist

 Get Gemini API key (free, no card)
 Create LinkedIn Developer App
 Get "Share on LinkedIn" product approved
 Run token_helper.py locally to get token + URN
 Create GitHub repo, push the files
 Add 3 secrets to GitHub
 Push .github/workflows/auto_post.yml
 Test with "Run workflow" button manually
 Sit back — posts go live automatically! 🚀