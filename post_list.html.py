< !-- templates / news / post_list.html -->

{ % extends
'news/base.html' %}

{ % block
content %}
< h1 > Новости
и
статьи < / h1 >

{ %
for post in posts %}
< div
style = "background: white; padding: 1rem; margin-bottom: 1rem;
border - radius: 4
px;
box - shadow: 0
2
px
4
px
rgba(0, 0, 0, 0.1);
">
< h3 >
< a
href = "{% url 'post_detail' post.pk %}"
style = "color: #333;" >
{{post.title}}
< / a >
< span
style = "font-size: 0.8rem; color: #666;" >
[{{post.get_post_type_display}}]
< / span >
< / h3 >
< p
style = "color: #666; font-size: 0.9rem;" >
Автор: {{post.author}} | {{post.created_at | date: "d.m.Y H:i"}}
< / p >
< p > {{post.text | truncatewords: 30}} < / p >

{ % if perms.news.edit_post %}
< a
href = "{% url 'post_edit' post.pk %}"


class ="btn btn-warning" >


Редактировать
< / a >
{ % endif %}
< / div >
{ % empty %}
< p > Пока
нет
постов. < / p >
{ % endfor %}
{ % endblock %}