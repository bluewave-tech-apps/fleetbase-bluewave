import Service, { inject as service } from '@ember/service';
import { tracked } from '@glimmer/tracking';
import { action } from '@ember/object';
import { debug } from '@ember/debug';
import { task } from 'ember-concurrency';

export const ALLOWED_LOCALES = ['ar-ae', 'en-us'];
export const DEFAULT_LOCALE = 'ar-ae';
export const LOCALE_STORAGE_KEY = 'masaar:locale';

export default class LanguageService extends Service {
    @service intl;
    @service fetch;
    @service session;
    @tracked locales = [];
    @tracked countries = [];
    @tracked currentLocale;
    @tracked availableLocales = {};

    get isRTL() {
        return (this.currentLocale || '').toLowerCase().startsWith('ar');
    }

    get languages() {
        const availableLanguages = [];
        for (let key in this.availableLocales) {
            if (!key || !this.availableLocales[key]) continue;

            availableLanguages.push({
                ...this.availableLocales[key],
                locale: key,
            });
        }

        return availableLanguages;
    }

    constructor() {
        super(...arguments);

        const intlLocales = (this.intl.locales || []).map((l) => (l || '').toLowerCase());
        this.locales = ALLOWED_LOCALES.filter((l) => intlLocales.includes(l));
        if (this.locales.length === 0) {
            this.locales = [...ALLOWED_LOCALES];
        }

        this.currentLocale = (this.getStoredLocale() || this.intl.primaryLocale || DEFAULT_LOCALE).toLowerCase();
        this.updateDocumentDirection(this.currentLocale);
        this.loadAvailableCountries.perform();

        // Check for locale change
        this.intl.onLocaleChanged(() => {
            this.currentLocale = (this.intl.primaryLocale || DEFAULT_LOCALE).toLowerCase();
            this.updateDocumentDirection(this.currentLocale);
        });
    }

    getStoredLocale() {
        if (typeof window === 'undefined' || !window.localStorage) {
            return null;
        }

        try {
            const raw = window.localStorage.getItem(LOCALE_STORAGE_KEY);
            const normalized = raw ? String(raw).trim().toLowerCase() : null;
            return normalized && ALLOWED_LOCALES.includes(normalized) ? normalized : null;
        } catch {
            return null;
        }
    }

    persistLocale(locale) {
        if (typeof window === 'undefined' || !window.localStorage || !locale) {
            return;
        }

        try {
            window.localStorage.setItem(LOCALE_STORAGE_KEY, String(locale).toLowerCase());
        } catch {
            // Ignore storage errors (private browsing / disabled storage).
        }
    }

    updateDocumentDirection(locale = this.currentLocale) {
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

    @action setPageLocale(selectedLocale) {
        const normalized = (selectedLocale || DEFAULT_LOCALE).toLowerCase();
        this.currentLocale = normalized;
        this.intl.setLocale([normalized]);
        this.updateDocumentDirection(normalized);
        this.persistLocale(normalized);
    }

    @action changeLocale(selectedLocale) {
        const normalized = (selectedLocale || DEFAULT_LOCALE).toLowerCase();
        this.setPageLocale(normalized);
        if (!this.session || this.session.isAuthenticated === true) {
            this.saveUserLocale.perform(normalized);
        }
    }

    @task *loadAvailableCountries() {
        try {
            this.countries = yield this.fetch.get(
                'lookup/countries',
                { columns: ['name', 'cca2', 'flag', 'emoji', 'languages'] },
                { fromCache: true, expirationInterval: 1, expirationIntervalUnit: 'week' }
            );
            this.availableLocales = this._createAvailableLocaleMap();
        } catch (error) {
            debug('Locale Error: ' + error.message);
            this.availableLocales = this._createAvailableLocaleMap();
        }
    }

    @task *saveUserLocale(locale) {
        try {
            yield this.fetch.post('users/locale', { locale });
        } catch (err) {
            debug('[LanguageService] Unable to save user locale: ' + err.message);
        }
    }

    getLanguage(languageName, options = { prop: 'language' }) {
        const { prop } = options;
        return this.languages?.find((l) => l[prop] === languageName) ?? null;
    }

    hasLanguage(languageName, options = { prop: 'language' }) {
        return this.getLanguage(languageName, options) !== null;
    }

    _createAvailableLocaleMap() {
        const localeMap = {};

        for (let i = 0; i < this.locales.length; i++) {
            const locale = (this.locales[i] || '').toLowerCase();
            if (!ALLOWED_LOCALES.includes(locale)) continue;

            const countryData = this._findCountryDataForLocale(locale);
            if (countryData) {
                localeMap[locale] = countryData;
            }
        }

        // Defensive defaults if lookup table is not yet loaded or missing items
        if (!localeMap['en-us']) {
            localeMap['en-us'] = { name: 'United States', cca2: 'US', emoji: '🇺🇸', language: 'English' };
        }
        if (!localeMap['ar-ae']) {
            localeMap['ar-ae'] = { name: 'United Arab Emirates', cca2: 'AE', emoji: '🇦🇪', language: 'العربية' };
        }

        return localeMap;
    }

    _findCountryDataForLocale(locale) {
        if (!locale || !locale.includes('-')) return null;
        const localeCountry = locale.split('-')[1]?.toLowerCase();
        const country = this.countries.find((country) => country.cca2?.toLowerCase() === localeCountry);

        if (country) {
            country.language = locale.startsWith('ar') ? 'العربية' : Object.values(country.languages || {})[0] || 'English';
        }

        return country;
    }
}
