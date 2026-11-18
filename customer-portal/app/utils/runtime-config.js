import config from '@fleetbase/customer-portal-app/config/environment';
import toBoolean from '@fleetbase/ember-core/utils/to-boolean';
import { set } from '@ember/object';
import { debug } from '@ember/debug';

const RUNTIME_CONFIG_MAP = {
    API_HOST: 'API.host',
    API_NAMESPACE: 'API.namespace',
    SOCKETCLUSTER_PATH: 'socket.path',
    SOCKETCLUSTER_HOST: 'socket.hostname',
    SOCKETCLUSTER_SECURE: 'socket.secure',
    SOCKETCLUSTER_PORT: 'socket.port',
    OSRM_HOST: 'osrm.host',
    STRIPE_KEY: 'stripe.publishableKey',
    PORTAL_COMPANY_SLUG: 'APP.defaultCompanySlug',
    CONSOLE_URL: 'APP.consoleUrl',
    EXTENSIONS: 'APP.extensions',
};

const CACHE_KEY = 'fleetbase_portal_runtime_config';
const CACHE_VERSION_KEY = 'fleetbase_portal_runtime_config_version';
const CACHE_TTL = 1000 * 60 * 60;

function coerceValue(key, value) {
    switch (key) {
        case 'SOCKETCLUSTER_PORT':
            return parseInt(value, 10);

        case 'SOCKETCLUSTER_SECURE':
            return toBoolean(value);

        case 'EXTENSIONS':
            return typeof value === 'string' ? value.split(',') : Array.from(value);

        default:
            return value;
    }
}

export function applyRuntimeConfig(rawConfig = {}) {
    Object.entries(rawConfig).forEach(([key, value]) => {
        if (value === undefined || value === null || value === '') {
            return;
        }

        const configPath = RUNTIME_CONFIG_MAP[key];
        if (configPath) {
            const coercedValue = coerceValue(key, value);
            set(config, configPath, coercedValue);
        } else {
            debug(`[Runtime Config] Ignored unknown key: ${key}`);
        }
    });
}

function getCachedConfig() {
    try {
        const cached = localStorage.getItem(CACHE_KEY);
        const cachedVersion = localStorage.getItem(CACHE_VERSION_KEY);

        if (!cached || !cachedVersion || cachedVersion !== config.APP.version) {
            return null;
        }

        const cacheData = JSON.parse(cached);
        if (Date.now() - cacheData.timestamp > CACHE_TTL) {
            return null;
        }

        return cacheData.config;
    } catch {
        return null;
    }
}

function setCachedConfig(runtimeConfig) {
    try {
        localStorage.setItem(CACHE_KEY, JSON.stringify({ config: runtimeConfig, timestamp: Date.now() }));
        localStorage.setItem(CACHE_VERSION_KEY, config.APP.version);
    } catch {
        // Ignore storage errors
    }
}

export default async function loadRuntimeConfig() {
    if (config.APP.disableRuntimeConfig) {
        return;
    }

    if (config?.environment === 'production') {
        const cachedConfig = getCachedConfig();
        if (cachedConfig) {
            applyRuntimeConfig(cachedConfig);
            return;
        }
    }

    try {
        const response = await fetch('/fleetbase.config.json', { cache: 'no-store' });
        if (!response.ok) {
            return;
        }

        const runtimeConfig = await response.json();
        applyRuntimeConfig(runtimeConfig);
        setCachedConfig(runtimeConfig);
    } catch (e) {
        debug(`[Runtime Config] Failed to load runtime config: ${e.message}`);
    }
}
