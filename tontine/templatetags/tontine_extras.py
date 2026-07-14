from django import template

register = template.Library()


@register.filter
def get_item(dictionnaire, cle):
    """Permet de faire dictionnaire[cle] dans un template (ex : {{ d|get_item:cle }})."""
    return dictionnaire.get(cle)
