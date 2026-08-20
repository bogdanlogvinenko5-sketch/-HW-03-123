<!-- Проверка конкретного права -->
{% if perms.news.create_post %}
    <a href="{% url 'post_create' %}">Создать пост</a>
{% endif %}

{% if perms.news.edit_post %}
    <a href="{% url 'post_edit' post.pk %}">Редактировать</a>
{% endif %}

<!-- Проверка принадлежности к группе -->
{% if user.groups.filter(name='authors').exists %}
    <p>Вы автор!</p>
{% endif %}