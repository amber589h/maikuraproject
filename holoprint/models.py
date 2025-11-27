from django.db import models

# Create your models here.
from holoaccounts.models import HoloUser

class Category(models.Model):
    # 投稿するHoloPrintのカテゴリ管理するモデル
    # 例：ピストンドア、ピストンボルト、カートイーター
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20)
    
    def __str__(self):
        return self.title
    
class HoloPrint(models.Model):
    # 投稿されたHoloPrintを管理するモデル
    user = models.ForeignKey(
        HoloUser,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
        )
    
    title = models.CharField(
        verbose_name='タイトル',
        max_length=50
    )

    deep = models.TextField(
        verbose_name='詳細'
    )

    image = models.ImageField(
        verbose_name='画像',
        upload_to= 'img'
    )

    holoprint = models.FileField(
        verbose_name='ファイル',
        upload_to= 'file'
    )

    def __str__(self):
        '''オブジェクトを文字列に変換して返す
        
        Returns(str):投稿記事のタイトル
        '''
        return self.title
