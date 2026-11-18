import Component from '@glimmer/component';
import { tracked } from '@glimmer/tracking';
import { inject as service } from '@ember/service';
import { action } from '@ember/object';
import calculatePosition from 'ember-basic-dropdown/utils/calculate-position';

export default class LocaleSelectorTrayComponent extends Component {
    @service intl;
    @service fetch;
    @service media;
    @service language;
    @tracked locales = [];
    @tracked currentLocale;

    get renderInPlace() {
        if (this.media.isMobile) return false;
        if (typeof this.args.renderInPlace === 'boolean') {
            return this.args.renderInPlace;
        }

        return false;
    }

    constructor() {
        super(...arguments);

        this.locales = this.language.locales;
        this.currentLocale = (this.language.currentLocale || this.intl.primaryLocale || 'en-us').toLowerCase();

        this.intl.onLocaleChanged(() => {
            this.currentLocale = (this.language.currentLocale || this.intl.primaryLocale || 'en-us').toLowerCase();
        });
    }

    @action calculatePosition(trigger, content) {
        if (this.media.isMobile) {
            content.classList.add('is-mobile');
            const triggerRect = trigger.getBoundingClientRect();
            const top = triggerRect.height + triggerRect.top;

            return { style: { left: '0px', right: '0px', top, padding: '0 0.5rem', width: '100%' } };
        }

        return calculatePosition(...arguments);
    }

    @action changeLocale(selectedLocale, dropdown) {
        const normalized = (selectedLocale || 'ar-ae').toLowerCase();
        this.currentLocale = normalized;
        this.language.changeLocale(normalized);
        dropdown?.actions?.close?.();
    }
}
