'use strict';

const fs = require('fs');
const path = require('path');
const Funnel = require('broccoli-funnel');
const mergeTrees = require('broccoli-merge-trees');

module.exports = {
    name: '@fleetbase/console',

    isDevelopingAddon() {
        return true;
    },

    treeForAddon(tree) {
        const enginePkgPath = require.resolve('@fleetbase/customer-portal-engine/package.json', {
            paths: [this.project.root],
        });
        const engineAddonDir = path.join(path.dirname(enginePkgPath), 'addon');
        const extensionFile = path.join(engineAddonDir, 'extension.js');

        let mergedTree = tree;
        if (fs.existsSync(extensionFile)) {
            const extensionShimTree = new Funnel(engineAddonDir, {
                files: ['extension.js'],
                getDestinationPath() {
                    return 'extensions/customer-portal.js';
                },
            });
            mergedTree = tree ? mergeTrees([tree, extensionShimTree], { overwrite: true }) : extensionShimTree;
        }

        return this._super.treeForAddon.call(this, mergedTree);
    },
};
