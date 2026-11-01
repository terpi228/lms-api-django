from celery import shared_task
from django.core.mail import send_mail

from materials.models import Course
from users.models import Subscription


@shared_task
def send_course_update_email(course_id):
    course = Course.objects.get(id=course_id)
    subscriptions = Subscription.objects.filter(course=course)

    for subscription in subscriptions:
        email = subscription.user.email
        send_mail(
            subject='Курс обновлён',
            message=f'В курсе «{course.title}» обновились материалы.',
            from_email=None,
            recipient_list=[email],
        )