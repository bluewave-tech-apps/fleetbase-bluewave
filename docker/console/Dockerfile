# ---- Build Stage ----
FROM node:22.22.0-alpine3.22 AS builder

WORKDIR /app

# Create the pnpm directory and set the PNPM_HOME environment variable
RUN mkdir -p /root/.pnpm
ENV PNPM_HOME=/root/.pnpm
ENV PATH=/root/.pnpm/bin:$PATH
ENV CI=true

# Set environment
ARG ENVIRONMENT=development
ARG API_HOST=
ARG STRIPE_KEY=
ARG DISABLE_RUNTIME_CONFIG=
ARG DISABLE_FLEETBASE_ATTRIBUTION=false
ENV API_HOST=$API_HOST
ENV STRIPE_KEY=$STRIPE_KEY
ENV DISABLE_RUNTIME_CONFIG=$DISABLE_RUNTIME_CONFIG
ENV DISABLE_FLEETBASE_ATTRIBUTION=$DISABLE_FLEETBASE_ATTRIBUTION

# Install global tools and build dependencies
RUN apk update && apk add --no-cache git openssh-client python3 make g++ \
    && npm install -g ember-cli pnpm

# Copy workspace packages and console
COPY packages /app/packages
COPY console /app/console

WORKDIR /app/console

# Install dependencies and build
RUN pnpm install --no-frozen-lockfile
RUN pnpm build --environment $ENVIRONMENT

# ---- Serve Stage ----
FROM nginx:alpine

# Copy the built console assets
COPY --from=builder /app/console/dist /usr/share/nginx/html

EXPOSE 4200

# Use custom nginx.conf
COPY console/nginx.conf /etc/nginx/conf.d/default.conf

# Start Nginx server
CMD ["nginx", "-g", "daemon off;"]

