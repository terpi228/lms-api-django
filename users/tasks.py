from datetime import timedelta

from celery import shared_task
from django.utils import timezone

from .models import User


@shared_task
def deactivate_inactive_users():
    cutoff = timezone.now() - timedelta(days=30)
    users = User.objects.filter(
        is_active = True,
        last_login__lt=cutoff,
    )
    update_count = users.update(is_active=False)
    return update_count