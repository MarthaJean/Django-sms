# Django SMS Sender

A Django web application for sending SMS messages, made for IT 120.

The user types a phone number and a message, clicks **Send SMS**, and sees whether it worked. It is for anyone who wants to send texts from a computer through their own Android phone.


## Workflow

1. The user enters a phone number and a message.
2. Django validates both fields and shows an error if something is wrong.
3. Django sends the message to the SIMGate API.
4. SIMGate tells the Android phone to send the text from its own SIM.
5. The page shows the result and saves the attempt in the message history.

## Main features

- Validation of the phone number and message
- Conversion of 09 numbers to the +63 format
- Clear success and error messages
- History of the 20 most recent messages
- Status refresh for queued messages
- Character counter

## Technologies and dependencies

- Python and Django
- requests, to call the SIMGate API
- python-dotenv, to load secret values from .env
- SQLite, to store the message history
- Bootstrap 5, for the page design
- SIMGate and an Android phone, to send the SMS

The exact package versions are in requirements.txt.

## Installation

These commands are for Windows. On Mac or Linux, activate with `source venv/bin/activate` and use `cp` instead of `copy`.

```
git clone [repository URL]
cd [repository folder]
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Generate a Django secret key:

```
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Open .env and replace the placeholder values:

```
DJANGO_SECRET_KEY='replace-me'
SIMGATE_API_KEY=replace-me
SIMGATE_DEVICE_ID=replace-me
```

Never upload .env to GitHub. It is already listed in .gitignore.

## SIMGate setup

1. Create an account at https://www.simgate.app/.
2. Install the SimGate Gateway app on an Android phone with an active SIM.
3. Allow the SMS permission and unrestricted battery use.
4. In the dashboard, generate a QR code and scan it with the app. The phone should show as Online.
5. Copy the Device ID and generate an API key, then put both in .env.
6. Send a test SMS from the dashboard to check that the phone works.

## How to run the app

```
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser. Restart the server after changing .env.

## Test procedures and expected results

| Test case | How to trigger it | Expected result |
|---|---|---|
| Valid number and message | Send to your own number | Message submitted to the phone |
| Empty phone number | Leave it blank | Enter the recipient's phone number. |
| Empty message | Leave it blank | Enter a message. |
| Invalid number | Type 12345 | Enter a valid number |
| Wrong credentials | Change one letter of the key in .env, then restart | The SMS service rejected our credentials |
| Network error | Turn off the computer's internet | Could not reach the SMS service |
| Successful response | Check the history table | Accepted by phone |

## Known limitations

- The Android phone must be online with an active SIM.
- "Accepted by phone" means the phone took the message. It does not confirm delivery.
- The SIMGate plan limits how many messages can be sent, and the carrier's SMS rates still apply.
- There is no login, so the app should only run locally.
