from django import forms

from .models import Priorities, RequestStatuses

SEARCH_MIN_LEN = 2
SEARCH_MAX_LEN = 100


class RequestListFilterForm(forms.Form):
    """Фильтры списка заявок (GET-параметры)."""

    search = forms.CharField(
        required=False,
        min_length=SEARCH_MIN_LEN,
        max_length=SEARCH_MAX_LEN,
        strip=True,
        label='Поиск',
        widget=forms.TextInput(attrs={'placeholder': 'Например, настройка принтера'}),
        error_messages={
            'min_length': f'Введите не менее {SEARCH_MIN_LEN} символов.',
            'max_length': f'Запрос не должен быть длиннее {SEARCH_MAX_LEN} символов.',
        },
    )
    status = forms.ModelChoiceField(
        queryset=RequestStatuses.objects.none(),
        required=False,
        empty_label='Все статусы',
        label='Статус',
    )
    priority = forms.ModelChoiceField(
        queryset=Priorities.objects.none(),
        required=False,
        empty_label='Все приоритеты',
        label='Приоритет',
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].queryset = RequestStatuses.objects.order_by('name')
        self.fields['priority'].queryset = Priorities.objects.order_by('name')

    def clean_search(self):
        value = self.cleaned_data.get('search', '')
        if value and value.isspace():
            raise forms.ValidationError('Строка поиска не может состоять только из пробелов.')
        return value
