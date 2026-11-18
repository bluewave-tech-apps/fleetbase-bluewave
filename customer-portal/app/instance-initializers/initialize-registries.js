import { debug } from '@ember/debug';

export function initialize(appInstance) {
    const registryService = appInstance.lookup('service:universe/registry-service');

    debug('[Initializing Registries] Creating customer-portal host registries...');

    registryService.createRegistries([
        '@fleetbase/console',
        'auth:login',
    ]);
}

export default {
    name: 'initialize-registries',
    after: 'load-extensions',
    initialize,
};
