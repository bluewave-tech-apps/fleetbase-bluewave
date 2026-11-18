import Route from '@ember/routing/route';
import { inject as service } from '@ember/service';
import { action } from '@ember/object';
import removeBootLoader from '../utils/remove-boot-loader';
import updateDocumentDirection from '../utils/update-document-direction';

export default class ApplicationRoute extends Route {
    @service('universe/hook-service') hookService;
    @service('universe/extension-manager') extensionManager;
    @service session;
    @service theme;
    @service urlSearchParams;
    @service intl;
    @service language;
    @service currentUser;
    @service router;

    @action willTransition(transition) {
        this.hookService.execute('application:will-transition', this.session, this.router, transition);
    }

    @action activate() {
        this.initializeTheme();
        this.initializeLocale();
    }

    @action loading(transition) {
        this.hookService.execute('application:loading', this.session, this.router, transition);
        return true;
    }

    async beforeModel(transition) {
        await this.session.setup();
        await this.extensionManager.waitForBoot();

        this.hookService.execute('application:before-model', this.session, this.router, transition);
    }

    afterModel() {
        if (!this.session.isAuthenticated) {
            removeBootLoader();
        }
    }

    initializeTheme() {
        this.theme.initialize({ bodyClassNames: ['fleetbase-portal'] });
    }

    initializeLocale() {
        const rawLocale = this.currentUser.getOption('locale', 'en-us');
        const locale = (rawLocale || 'en-us').toLowerCase();
        this.intl.setLocale([locale]);
        updateDocumentDirection(locale);
    }
}
