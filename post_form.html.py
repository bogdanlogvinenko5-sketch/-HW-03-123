< !-- templates / news / post_form.html -->

{ % extends
'news/base.html' %}

{ % block
title %}
{ % if object %}Редактирование
{ % else %}Создание
{ % endif %} поста
{ % endblock %}

{ % block
content %}
< div
style = "max-width: 800px;" >
< h2 >
{ % if object %}Редактирование
{ % else %}Создание
{ % endif %} поста
< / h2 >

< form
method = "post" >
{ % csrf_token %}
{{form.as_p}}
< button
type = "submit"


class ="btn" >


{ % if object %}Сохранить
{ % else %}Создать
{ % endif %}
< / button >
< a
href = "{% url 'post_list' %}"
style = "margin-left: 1rem;" >
Отмена
< / a >
< / form >
< / div >
{ % endblock %}