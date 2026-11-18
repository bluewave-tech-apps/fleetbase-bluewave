import Route from '@ember/routing/route';
import { inject as service } from '@ember/service';
import config from '@fleetbase/customer-portal-app/config/environment';

export default class AuthLoginRoute extends Route {
    @service router;

    beforeModel() {
        const consoleUrl = (config.APP?.consoleUrl || '').trim();
        if (consoleUrl && typeof window !== 'undefined') {
            window.location.assign(consoleUrl.replace(/\/+$/, '') + '/auth/login');
            return;
        }

        return this.router.replaceWith('customer-portal.portal-auth.login');
    }
}
