< !-- templates / account / signup.html -->

{ % extends
'news/base.html' %}

{ % block
title %}Регистрация
{ % endblock %}

{ % block
content %}
< div
style = "max-width: 400px; margin: 2rem auto;" >
< h2 > Регистрация < / h2 >

< form
method = "post"
action = "{% url 'account_signup' %}" >
{ % csrf_token %}

{ % if form.non_field_errors %}
< div


class ="alert" style="background: #f8d7da; color: #721c24;" >


{{form.non_field_errors}}
< / div >
{ % endif %}

< div
style = "margin-bottom: 1rem;" >
< label > Email: < / label >
< input
type = "email"
name = "email"


class ="form-control"


style = "width: 100%; padding: 0.5rem;"
required >
{ % if form.email.errors %}
< span
style = "color: red;" > {{form.email.errors}} < / span >
{ % endif %}
< / div >

< div
style = "margin-bottom: 1rem;" >
< label > Пароль: < / label >
< input
type = "password"
name = "password1"


class ="form-control"


style = "width: 100%; padding: 0.5rem;"
required >
{ % if form.password1.errors %}
< span
style = "color: red;" > {{form.password1.errors}} < / span >
{ % endif %}
< / div >

< div
style = "margin-bottom: 1rem;" >
< label > Подтвердите
пароль: < / label >
< input
type = "password"
name = "password2"


class ="form-control"


style = "width: 100%; padding: 0.5rem;"
required >
{ % if form.password2.errors %}
< span
style = "color: red;" > {{form.password2.errors}} < / span >
{ % endif %}
< / div >

{ % if redirect_field_value %}
< input
type = "hidden"
name = "{{ redirect_field_name }}"
value = "{{ redirect_field_value }}" >
{ % endif %}

< button
type = "submit"


class ="btn" style="width: 100%;" >


Зарегистрироваться
< / button >
< / form >

< p
style = "margin-top: 1rem;" >
< a
href = "{% url 'account_login' %}" > Уже
есть
аккаунт? Войти < / a >
< / p >
< / div >
{ % endblock %}