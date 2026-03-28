from .i18n import DEFAULT_LANGUAGE, SUPPORTED_LANGUAGES, normalize_language, translate


def site_i18n(request):
    current_language = normalize_language(request.session.get('site_language', DEFAULT_LANGUAGE))
    return {
        'current_language': current_language,
        'supported_languages': SUPPORTED_LANGUAGES,
        'translate_key': lambda key: translate(key, current_language),
    }
