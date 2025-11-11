from sqladmin import ModelView

from template_app.models import TemplateTable


class TemplateView(ModelView, model=TemplateTable):
    pass
