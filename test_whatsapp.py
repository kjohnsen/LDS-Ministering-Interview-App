import os
from twilio.rest import Client

def test_whatsapp_send_sms():
    account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
    auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
    from_number = os.environ.get('TWILIO_WHATSAPP_FROM_NUMBER')
    to_number = os.environ.get('TWILIO_TO_NUMBER')

    assert account_sid, "TWILIO_ACCOUNT_SID not set"
    assert auth_token, "TWILIO_AUTH_TOKEN not set"
    assert from_number, "TWILIO_WHATSAPP_FROM_NUMBER not set"
    assert to_number, "TWILIO_TO_NUMBER not set"

    client = Client(account_sid, auth_token)
    message = client.messages.create(
        from_=f"whatsapp:{from_number}",
        to=f"whatsapp:{to_number}",
        body='Test from Twilio WhatsApp'
    )
    assert message.sid
