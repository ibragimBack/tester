from sqladmin import ModelView

from languages.models import Language

class LanguageView(ModelView, model=Language):
    name = "Язык"
    name_plural = "Языки"
    icon = "fa-solid fa-language"
    page_size = 100

    column_list = ["id", "code", "name"]
    column_searchable_list = ["code"]
    column_sortable_list = ["id", "code", "name"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "code": {
            "placeholder": "Введите код языка"
        },
        "name": {
            "placeholder": "Введите название языка"
        }
    }
