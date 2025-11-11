from sqladmin import ModelView

from base_settings.models import BaseSetting

class BaseSettingView(ModelView, model=BaseSetting):
    name = "Настройка"
    name_plural = "Настройки"
    icon = "fa-solid fa-gear"
    page_size = 100

    column_list = ["id", "email"]
    column_searchable_list = ["email"]
    column_sortable_list = ["id", "email"]

    form_excluded_columns = ["created", "updated"]
    form_widget_args = {
        "instagram": {
            "placeholder": "Введите ссылку на Instagram"
        },
        "facebook": {
            "placeholder": "Введите ссылку на Facebook"
        },
        "email": {
            "placeholder": "Введите электронную почту"
        }
    }


