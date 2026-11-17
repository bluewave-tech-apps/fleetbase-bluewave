FROM fleetbase/fleetbase-api:latest AS base

ARG ENVIRONMENT=production
ENV APP_ENV=$ENVIRONMENT

COPY --chown=www-data:www-data ./Caddyfile /fleetbase/Caddyfile
COPY --chown=www-data:www-data ./packages /fleetbase/packages
COPY --chown=www-data:www-data ./api/composer.json ./api/composer.lock /fleetbase/api/

# Replace prebuilt local-workspace package directories with Composer path symlinks
RUN rm -rf \
    /fleetbase/api/vendor/fleetbase/core-api \
    /fleetbase/api/vendor/fleetbase/customer-portal-api \
    /fleetbase/api/vendor/fleetbase/fleetops-api \
    /fleetbase/api/vendor/fleetbase/ledger-api \
    /fleetbase/api/vendor/fleetbase/pallet-api \
    /fleetbase/api/vendor/fleetbase/storefront-api \
    /fleetbase/api/bootstrap/cache/*.php \
    && su www-data -s /bin/sh -c "composer install --no-scripts --optimize-autoloader --no-dev --no-cache --no-interaction"

COPY --chown=www-data:www-data ./api /fleetbase/api
RUN su www-data -s /bin/sh -c "composer dump-autoload -o && php artisan package:discover --ansi" \
    && mkdir -p /fleetbase/api/storage/logs \
    && chown -R www-data:www-data /fleetbase/api/storage /fleetbase/api/bootstrap/cache

FROM base AS app-dev
ENTRYPOINT ["docker-php-entrypoint"]
CMD ["sh", "-c", "php artisan octane:frankenphp --max-requests=1000 --port=8000 --host=0.0.0.0 --watch"]

FROM base AS app-prod
ENTRYPOINT ["docker-php-entrypoint"]
CMD ["sh", "-c", "php artisan octane:frankenphp --max-requests=1000 --port=8000 --host=0.0.0.0"]

FROM base AS events-dev
ENTRYPOINT []
CMD ["php", "artisan", "queue:work", "--tries=3", "--timeout=90"]

FROM base AS events-prod
ENTRYPOINT ["docker-php-entrypoint"]
CMD ["php", "artisan", "queue:work", "--tries=3", "--timeout=90"]

FROM base AS scheduler-dev
ENTRYPOINT []
CMD ["go-crond", "--verbose", "root:./crontab"]

FROM base AS scheduler-prod
ENTRYPOINT []
CMD ["go-crond", "--verbose", "root:./crontab"]

