import EmberRouter from '@ember/routing/router';
import config from '@fleetbase/customer-portal-app/config/environment';

export default class Router extends EmberRouter {
    location = config.locationType;
    rootURL = config.rootURL;
}

Router.map(function () {
    this.route('customer-access', { path: '/customer-access/:slug' });
    this.route('auth', function () {
        this.route('login');
    });
    this.route('customer-portal-landing-alias', { path: '/customer-portal/landing' });
    this.route('console', { path: '/_console' }, function () {
        this.route('home', { path: '/' });
        this.route('extensions');
        this.route('notifications');
    });
    this.mount('@fleetbase/customer-portal-engine', { as: 'customer-portal', path: '/' });
    this.route('catch', { path: '/*' });
});
