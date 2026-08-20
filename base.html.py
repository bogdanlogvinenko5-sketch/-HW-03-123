< !-- templates / news / base.html -->

< !DOCTYPE
html >
< html
lang = "ru" >
< head >
< meta
charset = "UTF-8" >
< meta
name = "viewport"
content = "width=device-width, initial-scale=1.0" >
< title > { % block
title %}News
Portal
{ % endblock %} < / title >
< style >
*{margin: 0;
padding: 0;
box - sizing: border - box;}
body
{font - family: Arial, sans - serif;
background:  # f5f5f5; }
.header
{
    background:  # 333;
        color: white;
padding: 1
rem;
display: flex;
justify - content: space - between;
align - items: center;
}
.header
a
{color: white;
text - decoration: none;
margin - left: 1
rem;}
.header
a: hover
{text - decoration: underline;}
.container
{max - width: 1200px;
margin: 0
auto;
padding: 2
rem;}
.btn
{
    display: inline - block;
padding: 0.5
rem
1
rem;
background:  # 007bff;
color: white;
text - decoration: none;
border - radius: 4
px;
border: none;
cursor: pointer;
}
.btn - success
{background:  # 28a745; }
.btn - warning
{background:  # ffc107; color: #333; }
.alert
{
    padding: 1rem;
margin - bottom: 1
rem;
border - radius: 4
px;
}
.alert - success
{background:  # d4edda; color: #155724; }
.messages
{list - style: none;}
< / style >
    < / head >
        < body >
        < div


class ="header" >

< div >
< a
href = "{% url 'post_list' %}" > < strong > News
Portal < / strong > < / a >
< / div >
< div >
{ % if user.is_authenticated %}
< span > Привет, {{user.email | default: user.username}}! < / span >
{ % if perms.news.create_post %}
< a
href = "{% url 'post_create' %}" > Создать
пост < / a >
{ % endif %}
< a
href = "{% url 'profile_edit' %}" > Редактировать
профиль < / a >
{ % if not user.groups.filter(name='authors').exists %}
< a
href = "{% url 'become_author' %}"


class ="btn btn-success" > Стать автором < / a >


{ % endif %}
< a
href = "{% url 'account_logout' %}" > Выйти < / a >
{ % else %}
< a
href = "{% url 'account_login' %}" > Войти < / a >
< a
href = "{% url 'account_signup' %}" > Регистрация < / a >
{ % endif %}
< / div >
< / div >

< div


class ="container" >


{ % if messages %}
< ul


class ="messages" >


{ %
for message in messages %}
< li


class ="alert alert-{{ message.tags }}" > {{message}} < / li >


{ % endfor %}
< / ul >
{ % endif %}

{ % block
content %}{ % endblock %}
< / div >
< / body >
< / html >