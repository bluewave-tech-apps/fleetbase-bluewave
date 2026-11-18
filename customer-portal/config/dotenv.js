/* eslint-env node */

'use strict';

module.exports = function () {
    return {
        clientAllowedKeys: ['API_HOST', 'CONSOLE_URL', 'PORTAL_COMPANY_SLUG'],
        fastbootAllowedKeys: [],
        failOnMissingKey: false,
        path: './.env',
    };
};
