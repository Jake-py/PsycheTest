from django import template

from psychetapp.i18n import DEFAULT_LANGUAGE, normalize_language, translate

register = template.Library()


@register.simple_tag(takes_context=True)
def tr(context, key):
    request = context.get('request')
    language_code = DEFAULT_LANGUAGE
    if request is not None:
        language_code = normalize_language(request.session.get('site_language', DEFAULT_LANGUAGE))
    return translate(key, language_code)
