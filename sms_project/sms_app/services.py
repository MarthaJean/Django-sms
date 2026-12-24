import requests
from django.conf import settings

ERRORS = {
    401: "The SMS service rejected our credentials. Check the server configuration.",
    403: "The SMS quota is used up, or this key cannot use the phone.",
    404: "The gateway phone is offline or not registered. Open the SimGate app.",
    429: "Too many requests. Please wait a moment and try again.",
    502: "The phone rejected this message. Check the number and the SIM load.",
    503: "Too many messages are waiting for the phone. Try again later.",
}


class SmsError(Exception):
    """Carries a message that is safe to show to the user."""


def call_simgate(method, path, **kwargs):
    if not settings.SIMGATE_API_KEY or not settings.SIMGATE_DEVICE_ID:
        raise SmsError("The SMS service is not configured yet.")
    try:
        response = requests.request(
            method,
            f"{settings.SIMGATE_BASE_URL}{path}",
            headers={"x-api-key": settings.SIMGATE_API_KEY},
            timeout=30,
            **kwargs,
        )
    except requests.Timeout:
        raise SmsError(
            "The SMS service took too long to answer. The message may still "
            "have been sent, so check the phone before trying again."
        )
    except requests.RequestException:
        raise SmsError("Could not reach the SMS service. Check your connection.")

    if response.status_code not in (200, 202):
        raise SmsError(
            ERRORS.get(response.status_code, "The SMS service returned an error.")
        )
    try:
        return response.json()
    except ValueError:
        raise SmsError("The SMS service sent an unreadable reply.")


def send_sms(phone_number, message):
    return call_simgate("POST", "/v1/sms/send", json={
        "deviceId": settings.SIMGATE_DEVICE_ID,
        "phoneNumber": phone_number,
        "message": message,
    })


def get_status(message_id):
    return call_simgate("GET", f"/v1/messages/{message_id}")