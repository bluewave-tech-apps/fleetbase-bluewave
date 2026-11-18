import customerPortalExtension from './extensions/customer-portal';

export const EXTENSION_LOADERS = {
    '@fleetbase/customer-portal-engine': () => customerPortalExtension,
};

export const getExtensionLoader = (packageName) => {
    return EXTENSION_LOADERS[packageName];
};

export default getExtensionLoader;
