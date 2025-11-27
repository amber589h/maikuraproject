from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView, DeleteView, CreateView, FormView

from .forms import HoloPrintForm, ContactForm
from django.contrib import messages
from django.core.mail import EmailMessage



from .models import HoloPrint

# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# method_decoratorをインポート
# デコレーターとは？
# 関数やクラスに「追加の機能」を簡単にくっつける仕組み
from django.utils.decorators import method_decorator
# login_requiredをインポート
# 「このページはログインしている人だけ見られるようにしたい！」
# というときに使うアクセス制限の機能
from django.contrib.auth.decorators import login_required
# Create your views here.

# class IndexView(TemplateView):
#     template_name ='index.html'
    


class IndexView(ListView):
    template_name = 'index.html'

    model = HoloPrint

@method_decorator(login_required, name='dispatch')
class CreateHoloPrintView(CreateView):
    # 使うデータベースを選択
    form_class = HoloPrintForm
    # テンプレート名
    template_name = 'post_holoprint.html'

    success_url = reverse_lazy('holoprint:post_done')

    def form_valid(self, form):


        postdata = form.save(commit=False)


        postdata.user = self.request.user


        postdata.save()

        return super().form_valid(form)
    
# 投稿ができたときに表示されるもの
class PostSuccessView(TemplateView):

    template_name ='post_success.html'
    

# 詳細ページ
class DetailView(DetailView):

    template_name = 'detail.html'
    model = HoloPrint



class ContactView(FormView):
    # このビューで使うHTMLテンプレートのファイル名
    template_name ='contact.html'

    # 使用するフォームのクラスを指定します。
    # ContactForm（名前・メール・件名・メッセージ）を使います。
    form_class = ContactForm

    # フォーム送信が成功した後に移動するURLです。
    success_url = reverse_lazy('holoprint:contact')

    # ユーザーがフォームに入力して「送信」ボタンを押す → POSTリクエストが発生
    # Djangoがフォームに入力された値をチェック（バリデーション）
    # 問題なければ form_valid() が呼ばれる
    # 問題があれば form_invalid() が呼ばれて、エラーメッセージ付きでフォームを再表示
    def form_valid(self, form):
        
        # フォームに入力されたデータをフィールド名を指定して取得
        # 入力されたデータを取り出す
        # cleaned_dataは、バリデーション（入力チェック）済みのデータです。
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']

        # 件名は「お問い合わせ: 件名」
        # 本文には、名前・メール・件名・メッセージが含まれます。
        # 件名は「お問い合わせ: 件名」
        # 本文には、名前・メール・件名・メッセージが含まれます。
        subject = 'お問い合わせ: {}'.format(title)
        message = \
          '送信者名: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}' \
          .format(name, email, title, message)

        # メールの送信元のアドレス(Gmail)
        from_email = 'knz009mori@gmail.com'
        # 送信先のメールアドレス(Gmail)
        to_list = ['knz009mori@gmail.com']        

        # EmailMessageオブジェクトを生成
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        
        # EmailMessageクラスのsend()でメールサーバーからメールを送信
        message.send()

        # 送信完了後に表示するメッセージ
        # 成功メッセージを表示
        # HTML
        # {% if messages %}
        #   {% for message in messages %} {{ message }} {% endfor %}
        # {% endif %}     
        messages.success(
          self.request, 'お問い合わせは正常に送信されました。')
        
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        # FormViewの標準の処理を呼び出して、success_urlへリダイレクトします。        
        return super().form_valid(form)