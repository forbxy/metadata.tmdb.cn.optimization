"""Build scraper image URLs for the selected proxy."""

from urllib.parse import quote


WSRV_PREFIX = 'https://wsrv.nl/?url='
IMAGECDN_PREFIX = 'https://imagecdn.app/v2/image/'


def get_image_proxy_prefix(settings):
    if settings is None:
        return WSRV_PREFIX
    provider = settings.getSettingString('image_proxy_provider')
    if provider == 'wsrv':
        return WSRV_PREFIX
    if provider == 'imagecdn':
        return IMAGECDN_PREFIX
    return settings.getSettingString('image_proxy_prefix') or WSRV_PREFIX


def proxy_image_url(image_url, prefix):
    if prefix == IMAGECDN_PREFIX:
        image_url = quote(image_url, safe='')
    return prefix + image_url
