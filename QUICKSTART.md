# Quick Start Checklist ✅

Use this checklist to deploy your WhatsApp bot step-by-step.

## ☐ Phase 1: Meta Setup (15 minutes)

1. ☐ Create Meta Developer account at developers.facebook.com
2. ☐ Create a new app (type: Business)
3. ☐ Add WhatsApp product to your app
4. ☐ Copy these values from WhatsApp > API Setup:
   - ☐ Phone Number ID: ___________________
   - ☐ Temporary Access Token: ___________________
5. ☐ Create a verify token (any random string): ___________________

## ☐ Phase 2: Code Preparation (5 minutes)

1. ☐ Create GitHub account (if you don't have one)
2. ☐ Create new repository: "whatsapp-bot"
3. ☐ Upload these files to your repository:
   - ☐ app.py
   - ☐ requirements.txt
   - ☐ README.md
   - ☐ .gitignore

## ☐ Phase 3: Render Deployment (10 minutes)

1. ☐ Create Render.com account
2. ☐ Create new Web Service
3. ☐ Connect your GitHub repository
4. ☐ Configure:
   - ☐ Build Command: `pip install -r requirements.txt`
   - ☐ Start Command: `gunicorn app:app`
   - ☐ Instance Type: Free
5. ☐ Add environment variables:
   - ☐ VERIFY_TOKEN=___________________
   - ☐ WHATSAPP_TOKEN=___________________
   - ☐ PHONE_NUMBER_ID=___________________
   - ☐ VERSION=v21.0
6. ☐ Deploy and wait for completion
7. ☐ Copy your app URL: https://_____________________.onrender.com

## ☐ Phase 4: Webhook Connection (5 minutes)

1. ☐ Go back to Meta Developer Console
2. ☐ Navigate to WhatsApp > Configuration
3. ☐ Click Edit on Webhook section
4. ☐ Enter Callback URL: https://your-app.onrender.com/webhook
5. ☐ Enter Verify Token: (same as you set in Render)
6. ☐ Click "Verify and Save"
7. ☐ Subscribe to "messages" webhook field

## ☐ Phase 5: Testing (10 minutes)

1. ☐ In Meta Console, go to WhatsApp > API Setup
2. ☐ Add your phone number as test recipient
3. ☐ Verify your phone with the code sent via WhatsApp
4. ☐ Send test messages:
   - ☐ Send "hi" - should get welcome message
   - ☐ Send "products" - should get product info
   - ☐ Send "hours" - should get business hours
5. ☐ Check Render logs if something doesn't work

## ☐ Phase 6: Customization (Ongoing)

1. ☐ Edit app.py with your business information:
   - ☐ Update product categories
   - ☐ Add real contact information
   - ☐ Update business hours
   - ☐ Add your location details
2. ☐ Commit changes to GitHub
3. ☐ Render auto-deploys your changes
4. ☐ Test again with WhatsApp

## ☐ Phase 7: Going Live (Optional - Later)

1. ☐ Create System User in Meta Business Settings
2. ☐ Generate permanent access token
3. ☐ Update WHATSAPP_TOKEN in Render
4. ☐ Register your business phone number
5. ☐ Complete business verification (for higher limits)

---

## Troubleshooting Quick Tips

**Webhook won't verify?**
- Double-check VERIFY_TOKEN matches in Render and Meta
- Make sure URL ends with /webhook
- Check Render logs for incoming requests

**Bot not responding?**
- Check if your phone is added as test recipient
- Verify WHATSAPP_TOKEN hasn't expired
- Look at Render logs for errors
- Make sure webhook is subscribed to "messages"

**Can't find something in Meta Console?**
- Meta updates their interface often
- Look for similar names (API Setup, Configuration, etc.)
- Check both App Dashboard and Business Settings

---

## Important URLs to Bookmark

- Meta Developer Console: https://developers.facebook.com/apps
- Render Dashboard: https://dashboard.render.com
- Your Bot URL: https://_____________________.onrender.com
- WhatsApp Documentation: https://developers.facebook.com/docs/whatsapp

---

**Estimated Total Time: 45-60 minutes**

Good luck! 🚀
