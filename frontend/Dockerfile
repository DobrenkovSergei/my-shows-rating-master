FROM oven/bun:1.3-alpine AS builder

ARG API_BASE_URL

WORKDIR /temp/dev

ENV NODE_ENV=development
ENV PUBLIC_API_BASE_URL=${API_BASE_URL}

RUN mkdir -p /temp/dev
COPY package.json bun.lock /temp/dev/

RUN cd /temp/dev
RUN bun install --frozen-lockfile

COPY . .
RUN bun run build

ENV NODE_ENV=production

RUN rm -rf node_modules && bun install --frozen-lockfile --production

FROM oven/bun:1.3-alpine

WORKDIR /src

ENV NODE_ENV=production

COPY --from=builder /temp/dev/node_modules node_modules
COPY --from=builder /temp/dev/build .
COPY package.json .

USER bun
ENTRYPOINT [ "bun", "run", "index.js" ]
