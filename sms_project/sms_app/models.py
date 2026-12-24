from django.db import models


class SmsMessage(models.Model):
    STATUSES = [
        ("queued", "Queued"),
        ("dispatching", "Sending to phone"),
        ("accepted", "Accepted by phone"),
        ("failed", "Failed"),
        ("expired", "Expired, not sent"),
        ("error", "Error"),
    ]
    phone_number = models.CharField(max_length=16)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUSES)
    provider_id = models.CharField(max_length=64, blank=True)
    error = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    @property
    def can_refresh(self):
        return self.status in ("queued", "dispatching")