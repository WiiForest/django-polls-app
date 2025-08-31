from django.contrib import admin
from .models import Question, Choice

class ChoiceInline(admin.TabularInline):  # Табличное отображение вариантов
    model = Choice
    extra = 3  # Количество пустых полей для новых вариантов

class QuestionAdmin(admin.ModelAdmin):
    # Поля для отображения в списке вопросов
    list_display = ('question_text', 'pub_date', 'was_published_recently')
    
    # Фильтры по дате справа
    list_filter = ['pub_date']
    
    # Поиск по тексту вопроса
    search_fields = ['question_text']
    
    # Порядок полей при редактировании
    fieldsets = [
        (None, {'fields': ['question_text']}),
        ('Дата публикации', {
            'fields': ['pub_date'],
            'classes': ['collapse']  # Сворачиваемый блок
        }),
    ]
    
    # Inline-редактирование вариантов ответов
    inlines = [ChoiceInline]

# Регистрируем модели с кастомной настройкой
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)  # Оставляем для отдельного доступа