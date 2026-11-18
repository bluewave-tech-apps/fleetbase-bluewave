# ==============================================================================
# FLEETBASE CUSTOMER PORTAL - MULTI-STAGE PRODUCTION DOCKERFILE
# ==============================================================================
# Build context must be the parent directory (delivery-apps-docker/) so the
# host app can resolve linked workspace packages under ../fleetbase-app/packages/.
# ==============================================================================

# ---- Build Stage ----
FROM node:22.22.0-alpine3.22 AS builder

WORKDIR /workspace

RUN mkdir -p /root/.pnpm
ENV PNPM_HOME=/root/.pnpm
ENV PATH=/root/.pnpm/bin:$PATH
ENV CI=true

ARG ENVIRONMENT=production
ARG API_HOST=http://localhost:8000
ARG API_NAMESPACE=int/v1
ARG SOCKETCLUSTER_HOST=localhost
ARG SOCKETCLUSTER_PORT=38000
ARG SOCKETCLUSTER_PATH=/socketcluster/
ARG SOCKETCLUSTER_SECURE=false
ARG OSRM_HOST=https://router.project-osrm.org
ARG STRIPE_KEY=
ARG PORTAL_COMPANY_SLUG=
ARG CONSOLE_URL=
ARG DISABLE_RUNTIME_CONFIG=false
ARG DISABLE_FLEETBASE_ATTRIBUTION=false

ENV ENVIRONMENT=$ENVIRONMENT \
    API_HOST=$API_HOST \
    API_NAMESPACE=$API_NAMESPACE \
    SOCKETCLUSTER_HOST=$SOCKETCLUSTER_HOST \
    SOCKETCLUSTER_PORT=$SOCKETCLUSTER_PORT \
    SOCKETCLUSTER_PATH=$SOCKETCLUSTER_PATH \
    SOCKETCLUSTER_SECURE=$SOCKETCLUSTER_SECURE \
    OSRM_HOST=$OSRM_HOST \
    STRIPE_KEY=$STRIPE_KEY \
    PORTAL_COMPANY_SLUG=$PORTAL_COMPANY_SLUG \
    CONSOLE_URL=$CONSOLE_URL \
    DISABLE_RUNTIME_CONFIG=$DISABLE_RUNTIME_CONFIG \
    DISABLE_FLEETBASE_ATTRIBUTION=$DISABLE_FLEETBASE_ATTRIBUTION

RUN apk update && apk add --no-cache git openssh-client python3 make g++ \
    && npm install -g ember-cli pnpm@11.0.9

# Copy linked Fleetbase workspace packages required by customer-portal-engine
COPY packages/customer-portal /workspace/packages/customer-portal
COPY packages/ember-core /workspace/packages/ember-core
COPY packages/ember-ui /workspace/packages/ember-ui
COPY packages/fleetops-data /workspace/packages/fleetops-data

# Copy standalone customer-portal host app
COPY customer-portal /workspace/customer-portal

WORKDIR /workspace/customer-portal

RUN pnpm install --no-frozen-lockfile
RUN pnpm build --environment=$ENVIRONMENT

# ---- Serve Stage ----
FROM nginx:1.27-alpine AS runner

COPY --from=builder /workspace/customer-portal/dist /usr/share/nginx/html
COPY customer-portal/nginx/nginx.conf /etc/nginx/conf.d/default.conf
COPY customer-portal/nginx/docker-entrypoint.d/40-generate-runtime-config.sh /docker-entrypoint.d/40-generate-runtime-config.sh

RUN sed -i 's/\r$//' /docker-entrypoint.d/40-generate-runtime-config.sh \
    && chmod +x /docker-entrypoint.d/40-generate-runtime-config.sh

EXPOSE 4300

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD wget -q -O /dev/null http://127.0.0.1:4300/healthz || exit 1

CMD ["nginx", "-g", "daemon off;"]
