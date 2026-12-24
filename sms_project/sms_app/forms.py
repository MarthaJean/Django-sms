import re

from django import forms


class SmsForm(forms.Form):
    phone_number = forms.CharField(
        label="Recipient phone number",
        max_length=20,
        error_messages={"required": "Enter the recipient's phone number."},
        widget=forms.TextInput(attrs={
            "class": "form-control", "placeholder": "09171234567 or +639171234567",
        }),
    )
    message = forms.CharField(
        max_length=480,
        error_messages={"required": "Enter a message."},
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 4}),
    )

    def clean_phone_number(self):
        number = re.sub(r"[\s()-]", "", self.cleaned_data["phone_number"])
        if re.fullmatch(r"09[0-9]{9}", number):
            number = "+63" + number[1:]
        if number.startswith("+63"):
            valid = re.fullmatch(r"\+639[0-9]{9}", number)
        else:
            valid = re.fullmatch(r"\+[1-9][0-9]{7,14}", number)
        if not valid:
            raise forms.ValidationError(
                "Enter a valid number, such as 09171234567 or +639171234567."
            )
        return number