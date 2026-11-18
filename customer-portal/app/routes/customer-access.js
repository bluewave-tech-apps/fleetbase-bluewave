import Route from '@ember/routing/route';
import { inject as service } from '@ember/service';

export default class CustomerAccessRoute extends Route {
    @service router;

    beforeModel(transition) {
        const slug = transition?.to?.params?.slug;
        if (slug) {
            return this.router.replaceWith('customer-portal', { queryParams: { company: slug } });
        }

        return this.router.replaceWith('customer-portal');
    }
}
