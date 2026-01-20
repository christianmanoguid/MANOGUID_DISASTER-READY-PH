from django import template

register = template.Library()

@register.simple_tag
def nav_active(request, pattern):
    return "active" if pattern in request.path else ""
