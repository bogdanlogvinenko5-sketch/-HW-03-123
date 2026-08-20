< !-- templates / account / login.html -->

{ % extends
'news/base.html' %}

{ % block
title %}Вход
{ % endblock %}

{ % block
content %}
< div
style = "max-width: 400px; margin: 2rem auto;" >
< h2 > Вход
в
систему < / h2 >

< form
method = "post"
action = "{% url 'account_login' %}" >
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
name = "login"


class ="form-control"


style = "width: 100%; padding: 0.5rem;"
required >
< / div >

< div
style = "margin-bottom: 1rem;" >
< label > Пароль: < / label >
< input
type = "password"
name = "password"


class ="form-control"


style = "width: 100%; padding: 0.5rem;"
required >
< / div >

< div
style = "margin-bottom: 1rem;" >
< label >
< input
type = "checkbox"
name = "remember" > Запомнить
меня
< / label >
< / div >

{ % if redirect_field_value %}
< input
type = "hidden"
name = "{{ redirect_field_name }}"
value = "{{ redirect_field_value }}" >
{ % endif %}

< button
type = "submit"


class ="btn" style="width: 100%;" > Войти < / button >

< / form >

< hr
style = "margin: 2rem 0;" >

< h3 > Войти
через: < / h3 >
< a
href = "{% url 'yandex_login' %}"


class ="btn"


style = "background: #ff0000; margin-top: 0.5rem;" >
Войти
через
Яндекс
< / a >

< p
style = "margin-top: 1rem;" >
< a
href = "{% url 'account_signup' %}" > Нет
аккаунта? Зарегистрироваться < / a >
< / p >
< / div >
{ % endblock %}