from django.apps import AppConfig
from django.apps import AppConfig

class MysiteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'MySite'


class MySiteConfig(AppConfig):
    name = 'MySite'

    def ready(self):
        import MySite.signals 
