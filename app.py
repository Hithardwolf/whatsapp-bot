import os
import sys
import json
from flask import Flask, request, jsonify
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration from environment variables
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
VERSION = os.getenv("VERSION", "v21.0")

# Validate required environment variables
if not all([VERIFY_TOKEN, WHATSAPP_TOKEN, PHONE_NUMBER_ID]):
    print("ERROR: Missing required environment variables!")
    print("Please set: VERIFY_TOKEN, WHATSAPP_TOKEN, PHONE_NUMBER_ID")
    sys.exit(1)


def send_whatsapp_message(to, message):
    """Send a text message via WhatsApp API"""
    url = f"https://graph.facebook.com/{VERSION}/{PHONE_NUMBER_ID}/messages"
    
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": message}
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")
        return None


def process_message(message_body, from_number):
    """
    Process incoming message and return appropriate response
    Customize this function based on your business needs
    """
    message_lower = message_body.lower().strip()
    
    # Welcome/Hello messages
    if any(word in message_lower for word in ["hi", "hello", "hey", "start"]):
        return f"Hello! 👋 Welcome to our customer service. How can I help you today?\n\nYou can ask about:\n📦 Products\n💰 Pricing\n🕐 Hours\n📍 Location\n👤 Support"
    
    # Product inquiries
    elif any(word in message_lower for word in ["product", "products", "catalog", "what do you sell"]):
        return "Here are our main product categories:\n\n1️⃣ Category A\n2️⃣ Category B\n3️⃣ Category C\n\nWhich one interests you? Reply with the number."
    
    # Pricing inquiries
    elif any(word in message_lower for word in ["price", "pricing", "cost", "how much"]):
        return "For detailed pricing information, please:\n\n📧 Email: sales@yourcompany.com\n📞 Call: +1234567890\n\nOr tell me which specific product you're interested in!"
    
    # Business hours
    elif any(word in message_lower for word in ["hours", "timing", "open", "close", "when"]):
        return "🕐 Our Business Hours:\n\nMonday - Friday: 9 AM - 6 PM\nSaturday: 10 AM - 4 PM\nSunday: Closed\n\nTimezone: Your Local Time"
    
    # Location
    elif any(word in message_lower for word in ["location", "address", "where", "directions"]):
        return "📍 Our Location:\n\n123 Business Street\nCity, State 12345\nCountry\n\nWe're open for visits during business hours!"
    
    # Support/Help
    elif any(word in message_lower for word in ["support", "help", "issue", "problem"]):
        return "I'm here to help! Please describe your issue, or:\n\n📧 Email: support@yourcompany.com\n📞 Call: +1234567890\n\nA team member will assist you shortly!"
    
    # Thank you
    elif any(word in message_lower for word in ["thank", "thanks", "great"]):
        return "You're welcome! 😊 Is there anything else I can help you with?"
    
    # Default response
    else:
        return f"I received your message: '{message_body}'\n\nI'm still learning! For now, try asking about:\n• Products\n• Pricing\n• Hours\n• Location\n• Support\n\nOr contact us directly at support@yourcompany.com"


@app.route("/")
def home():
    """Health check endpoint"""
    return jsonify({
        "status": "active",
        "message": "WhatsApp Bot is running!",
        "version": "1.0"
    })


@app.route("/webhook", methods=["GET"])
def webhook_verification():
    """
    Webhook verification endpoint for Meta
    This is called when you set up the webhook in Meta Developer Console
    """
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    
    if mode and token:
        if mode == "subscribe" and token == VERIFY_TOKEN:
            print("Webhook verified successfully!")
            return challenge, 200
        else:
            print("Verification failed: Invalid verify token")
            return "Forbidden", 403
    
    return "Bad Request", 400


@app.route("/webhook", methods=["POST"])
def webhook_handler():
    """
    Main webhook handler - receives messages from WhatsApp
    """
    try:
        data = request.get_json()
        
        # Log incoming webhook for debugging
        print("Webhook received:")
        print(json.dumps(data, indent=2))
        
        # Check if this is a valid WhatsApp message
        if data.get("object") == "whatsapp_business_account":
            entries = data.get("entry", [])
            
            for entry in entries:
                changes = entry.get("changes", [])
                
                for change in changes:
                    value = change.get("value", {})
                    messages = value.get("messages", [])
                    
                    for message in messages:
                        # Extract message details
                        from_number = message.get("from")
                        message_id = message.get("id")
                        message_type = message.get("type")
                        
                        # Only process text messages
                        if message_type == "text":
                            message_body = message.get("text", {}).get("body", "")
                            
                            print(f"Message from {from_number}: {message_body}")
                            
                            # Process message and get response
                            response_text = process_message(message_body, from_number)
                            
                            # Send response
                            send_result = send_whatsapp_message(from_number, response_text)
                            
                            if send_result:
                                print(f"Response sent successfully to {from_number}")
                            else:
                                print(f"Failed to send response to {from_number}")
                        
                        elif message_type in ["image", "video", "audio", "document"]:
                            # Handle media messages
                            response = "Thanks for the media! Our team will review it shortly. 📎"
                            send_whatsapp_message(from_number, response)
                        
                        else:
                            # Handle other message types
                            response = "I received your message but can only handle text for now. Please send a text message! 📝"
                            send_whatsapp_message(from_number, response)
        
        return jsonify({"status": "success"}), 200
    
    except Exception as e:
        print(f"Error processing webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
