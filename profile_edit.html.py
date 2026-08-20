< !-- templates / news / profile_edit.html -->

{ % extends
'news/base.html' %}

{ % block
title %}Редактирование
профиля
{ % endblock %}

{ % block
content %}
< div
style = "max-width: 500px;" >
< h2 > Редактирование
профиля < / h2 >

< form
method = "post" >
{ % csrf_token %}
{{form.as_p}}
< button
type = "submit"


class ="btn" > Сохранить < / button >

< a
href = "{% url 'post_list' %}"
style = "margin-left: 1rem;" >
Отмена
< / a >
< / form >
< / div >
{ % endblock %}