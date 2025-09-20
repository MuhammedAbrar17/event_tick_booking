from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_booking_confirmation_email(user_email, event_title, seats):
    # If SMTP configured, send actual email
    # Here, just log to console
    logger.info(f"Confirmation email sent to {user_email} for {seats} seat(s) at {event_title}")
    return f"Email sent to {user_email}"
