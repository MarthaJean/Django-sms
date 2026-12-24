from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import SmsForm
from .models import SmsMessage
from .services import SmsError, get_status, send_sms


def compose(request):
    form = SmsForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        sms = SmsMessage(
            phone_number=form.cleaned_data["phone_number"],
            message=form.cleaned_data["message"],
        )
        try:
            result = send_sms(sms.phone_number, sms.message)
        except SmsError as error:
            sms.status = "error"
            sms.error = str(error)
            messages.error(request, sms.error)
        else:
            sms.provider_id = result.get("messageId", "")
            if result.get("queued"):
                sms.status = "queued"
                messages.warning(request, "Message queued. The phone is reconnecting.")
            else:
                sms.status = "accepted"
                messages.success(
                    request,
                    "Message submitted to the phone. Delivery is not confirmed.",
                )
        sms.save()
        return redirect("compose")
    return render(request, "sms_app/compose.html", {
        "form": form,
        "history": SmsMessage.objects.all()[:20],
    })


@require_POST
def refresh_status(request, pk):
    sms = get_object_or_404(SmsMessage, pk=pk, status__in=["queued", "dispatching"])
    try:
        result = get_status(sms.provider_id)
    except SmsError as error:
        messages.error(request, str(error))
    else:
        sms.status = result.get("status", sms.status)
        sms.error = result.get("errorMessage") or ""
        sms.save()
        messages.info(request, f"Current status: {sms.get_status_display()}")
    return redirect("compose")