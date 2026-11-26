import ApplicationSerializer from '@fleetbase/ember-core/serializers/application';
import { EmbeddedRecordsMixin } from '@ember-data/serializer/rest';

const DEFAULT_REMOTE_ICON_URL = 'https://flb-assets.s3.ap-southeast-1.amazonaws.com/static/fleetbase-icon.png';
const DEFAULT_REMOTE_LOGO_URL = 'https://flb-assets.s3.ap-southeast-1.amazonaws.com/static/fleetbase-logo.png';

export default class BrandSerializer extends ApplicationSerializer.extend(EmbeddedRecordsMixin) {
    /**
     * Normalize brand payload so uncustomized remote Fleetbase defaults resolve
     * to the local customer-portal/public Masaar assets.
     */
    normalize(modelClass, resourceHash, prop) {
        const normalized = super.normalize(modelClass, resourceHash, prop);
        const attrs = normalized?.data?.attributes;

        if (attrs) {
            if (!attrs.icon_uuid && (!attrs.icon_url || attrs.icon_url === DEFAULT_REMOTE_ICON_URL || attrs.icon_url.includes('icon.png'))) {
                attrs.icon_url = '/images/fleetbase-logo-svg.svg';
            }

            if (!attrs.logo_uuid && (!attrs.logo_url || attrs.logo_url === DEFAULT_REMOTE_LOGO_URL)) {
                attrs.logo_url = '/images/fleetbase-logo-svg.svg';
            }

            if (!attrs.name || attrs.name === 'Fleetbase') {
                attrs.name = 'Masaar';
            }
        }

        return normalized;
    }
}
