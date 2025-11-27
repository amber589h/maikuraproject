from django.db import models

# AbstractBaseUserのインポート
# こいつにはデフォでいろいろなものが定義されている
from django.contrib.auth.models import AbstractUser
# Create your models here.

class HoloUser(AbstractUser):
    pass