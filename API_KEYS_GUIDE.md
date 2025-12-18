# API Keys Setup Guide

This guide will walk you through getting all the required API keys for the Restaurant Finder application.

## Required API Keys

1. **Google Cloud Platform** - For Geocoding and Places APIs
2. **Anthropic Claude** - For AI natural language processing (recommended)

---

## Part 1: Google Cloud Platform API Key

### Step 1: Create Google Cloud Account

1. Go to **https://console.cloud.google.com**
2. Sign in with your Google account (or create one)
3. You may need to accept terms of service

### Step 2: Create a New Project

1. Click the project dropdown at the top (says "Select a project")
2. Click **"NEW PROJECT"**
3. Enter project name: `restaurant-finder`
4. Click **"CREATE"**
5. Wait for project creation (few seconds)
6. Select your new project from the dropdown

### Step 3: Enable Billing

⚠️ **Important**: Google requires billing info, but provides $300 free credit for new users.

1. Go to **Billing** in the left menu (or search for "billing")
2. Click **"Link a billing account"** or **"Create account"**
3. Follow prompts to add payment method
4. You get **$300 free credits** for 90 days
5. After credits, costs are minimal:
   - Geocoding: ~$5 per 1,000 requests
   - Places Search: ~$17 per 1,000 requests
   - First $200/month is FREE with monthly credit

### Step 4: Enable Required APIs

#### Enable Geocoding API:
1. In the search bar at top, type: **"Geocoding API"**
2. Click on **"Geocoding API"** in results
3. Click the blue **"ENABLE"** button
4. Wait for it to enable

#### Enable Places API:
1. In the search bar, type: **"Places API"**
2. Click on **"Places API"** in results
3. Click the blue **"ENABLE"** button
4. Wait for it to enable

### Step 5: Create API Key

1. In the left menu, go to **"APIs & Services"** → **"Credentials"**
2. Click **"+ CREATE CREDENTIALS"** at the top
3. Select **"API key"**
4. A popup will show your API key - **COPY IT NOW**
5. Click **"CLOSE"**

### Step 6: Restrict API Key (Recommended for Security)

1. Click on your newly created API key in the list
2. Under "API restrictions":
   - Select **"Restrict key"**
   - Check only:
     - ✅ Geocoding API
     - ✅ Places API
3. Click **"SAVE"**

### Step 7: Save Your Key

Your Google API key looks like: `AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`

**Keep this safe - you'll need it for the .env file!**

---

## Part 2: Anthropic Claude API Key

### Step 1: Create Anthropic Account

1. Go to **https://console.anthropic.com**
2. Click **"Sign Up"** (top right)
3. Enter your email and create password
4. Verify your email address

### Step 2: Add Payment Method

1. After signing in, go to **"Settings"** or **"Billing"**
2. Click **"Add Payment Method"**
3. Enter your credit card information
4. Anthropic charges pay-as-you-go:
   - Claude 3.5 Sonnet: ~$3 per million input tokens
   - Very affordable: ~$0.01-0.05 per restaurant search

### Step 3: Create API Key

1. Go to **"API Keys"** in the left menu
2. Click **"Create Key"** or **"+ Create API Key"**
3. Give it a name: `restaurant-finder`
4. Click **"Create Key"**
5. **COPY YOUR API KEY IMMEDIATELY** - it won't be shown again!

### Step 4: Save Your Key

Your Anthropic API key looks like: `sk-ant-XXXXXXXXXXXXXXXXXXXXXXXXXXXX`

**Keep this safe - you'll need it for the .env file!**

---

## Part 3: Configure Your Backend

Now that you have both keys, let's add them to your backend:

### Step 1: Edit the .env file

```bash
cd /home/ubuntu/restaurant-finder/backend
nano .env
```

### Step 2: Add Your Keys

Paste your keys into the file:

```bash
# Google Cloud Platform API Key
GOOGLE_MAPS_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# Anthropic Claude API Key
ANTHROPIC_API_KEY=sk-ant-XXXXXXXXXXXXXXXXXXXXXXXXXXXX

# Keep the rest of the settings as default
API_HOST=0.0.0.0
API_PORT=8000
DEFAULT_SEARCH_RADIUS=5000
MAX_RESULTS=10
MIN_RATING=3.5
CORS_ORIGINS=["http://localhost:3000","http://localhost:3001"]
```

### Step 3: Save and Exit

- Press `Ctrl + O` to save
- Press `Enter` to confirm
- Press `Ctrl + X` to exit

---

## Alternative: OpenAI API Key (Instead of Anthropic)

If you prefer to use OpenAI instead of Anthropic:

### Step 1: Create OpenAI Account

1. Go to **https://platform.openai.com**
2. Sign up or log in
3. Go to **"API Keys"** section
4. Click **"Create new secret key"**
5. Copy your key: `sk-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`

### Step 2: Use in .env

Instead of `ANTHROPIC_API_KEY`, use:

```bash
OPENAI_API_KEY=sk-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

**Note**: OpenAI costs are similar but Claude is recommended for better parsing quality.

---

## Verification

### Test Your Keys

#### Test Google API Key:
```bash
curl "https://maps.googleapis.com/maps/api/geocode/json?address=New+York&key=YOUR_GOOGLE_KEY"
```

You should see JSON with location data (not an error).

#### Test Anthropic API Key:
```bash
cd /home/ubuntu/restaurant-finder/backend
source venv/bin/activate
python -c "from anthropic import Anthropic; client = Anthropic(); print('✅ API key works!')"
```

---

## Troubleshooting

### "API key not valid"
- Make sure you copied the entire key
- Check for extra spaces
- Verify the API is enabled in Google Cloud Console

### "Billing not enabled"
- Go back to Google Cloud Console → Billing
- Link a billing account to your project

### "API not enabled"
- Go to Google Cloud Console
- Search for the API name
- Click "ENABLE"

### "Invalid Anthropic API key"
- Keys start with `sk-ant-`
- Make sure you copied the full key
- Check if billing is set up

---

## Cost Estimates

### Expected costs for testing (first month):

**Google APIs:**
- Free $200/month credit covers most development
- ~100 searches = $1.70 (without credits)

**Anthropic Claude:**
- ~100 searches = $0.50 - $5.00
- Very affordable for testing

**Total estimated cost**: Nearly FREE for development (with credits)

---

## Security Best Practices

1. **Never commit .env files to Git** (already in .gitignore)
2. **Restrict Google API keys** to only needed APIs
3. **Set up billing alerts** in Google Cloud Console
4. **Rotate keys regularly** in production
5. **Use environment-specific keys** (dev vs prod)

---

## Need Help?

If you run into issues:
1. Check the error messages carefully
2. Verify billing is enabled (Google requires this)
3. Make sure APIs are enabled in Google Cloud Console
4. Ensure keys are copied completely without spaces

---

## Next Steps

Once you have your keys configured in `/home/ubuntu/restaurant-finder/backend/.env`:

1. Start the backend:
   ```bash
   cd /home/ubuntu/restaurant-finder/backend
   source venv/bin/activate
   python run.py
   ```

2. Start the frontend:
   ```bash
   cd /home/ubuntu/restaurant-finder/frontend
   npm run dev
   ```

3. Open http://localhost:3000 and test!

---

**✅ You're ready to go once both API keys are working!**
