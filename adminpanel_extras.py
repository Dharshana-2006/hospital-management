"""
Custom template filter needed for the appointment calendar page:
Django templates can't do `mydict[some_variable]` directly, only
`mydict.literal_key`, so we provide a small `get_item` filter instead.
"""
from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Usage in template: {{ my_dict|get_item:some_key }}"""
    return dictionary.get(key)
