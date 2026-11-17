export default function updateDocumentDirection(locale) {
    if (typeof document === 'undefined') {
        return;
    }
    const isRTL = (locale || '').toLowerCase().startsWith('ar');
    const dir = isRTL ? 'rtl' : 'ltr';
    const lang = isRTL ? 'ar' : 'en';

    document.documentElement.setAttribute('dir', dir);
    document.documentElement.setAttribute('lang', lang);

    if (isRTL) {
        document.documentElement.classList.add('rtl');
        if (document.body) {
            document.body.classList.add('rtl');
        }
    } else {
        document.documentElement.classList.remove('rtl');
        if (document.body) {
            document.body.classList.remove('rtl');
        }
    }
}
