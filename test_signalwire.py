import os
from signalwire.rest import Client as signalwire_client

def test_signalwire_send_sms():
    project_id = os.environ.get('SIGNALWIRE_PROJECT_ID')
    auth_token = os.environ.get('SIGNALWIRE_AUTH_TOKEN')
    space_url = os.environ.get('SIGNALWIRE_SPACE_URL')
    from_number = os.environ.get('SIGNALWIRE_FROM_NUMBER')
    to_number = os.environ.get('SIGNALWIRE_TO_NUMBER')

    assert project_id, "SIGNALWIRE_PROJECT_ID not set"
    assert auth_token, "SIGNALWIRE_AUTH_TOKEN not set"
    assert space_url, "SIGNALWIRE_SPACE_URL not set"
    assert from_number, "SIGNALWIRE_FROM_NUMBER not set"
    assert to_number, "SIGNALWIRE_TO_NUMBER not set"

    client = signalwire_client(project_id, auth_token, signalwire_space_url=space_url)
    message = client.messages.create(
        from_=from_number,
        to=to_number,
        body='Test from SignalWire'
    )
    assert message.sid
