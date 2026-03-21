from django.db.models.signals import post_save
from django.dispatch import receiver


def set_google_user_defaults(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        if not user.role:
            user.role = 'member'
        if not user.first_name and instance.extra_data:
            user.first_name = instance.extra_data.get('given_name', '')
            user.last_name = instance.extra_data.get('family_name', '')
        user.save()


def connect_signals():
    try:
        from allauth.socialaccount.models import SocialAccount
        post_save.connect(set_google_user_defaults, sender=SocialAccount)
    except ImportError:
        pass
