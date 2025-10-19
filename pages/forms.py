from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body']
    
    def clean_title(self):
        t = self.cleaned_data['title']
        if "test" in t.lower():
            raise forms.ValidationError("Title cannot contain the word 'test'.")
        if len(t) < 3:
            raise forms.ValidationError('Title too short.')
        return t

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author', 'text']
    
    def clean_author(self):
        author = self.cleaned_data['author']
        if len(author.strip()) < 1:
            raise forms.ValidationError('Author name is required.')
        return author
    
    def clean_text(self):
        text = self.cleaned_data['text']
        if len(text.strip()) < 1:
            raise forms.ValidationError('Comment text is required.')
        return text