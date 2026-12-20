from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone

from .models import Comment, Post

User = get_user_model()


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        exclude = ('author',)
        widgets = {
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'},
            ),
        }

    def clean_pub_date(self):
        pub_date = self.cleaned_data['pub_date']
        now = timezone.now().replace(second=0, microsecond=0)
        is_new = not self.instance.pk
        if (is_new or 'pub_date' in self.changed_data) and pub_date < now:
            raise forms.ValidationError(
                'Нельзя публиковать запись в прошлом.'
            )
        return pub_date


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ('text',)


class UserEditForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')
