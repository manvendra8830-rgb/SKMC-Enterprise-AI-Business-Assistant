FROM node:22-bookworm-slim
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY dist ./dist
COPY platform ./platform
COPY database-structure.sql ./
COPY database-structure-incremental.sql ./
COPY tally-export-config.yaml ./
COPY tally-export-config-incremental.yaml ./
RUN mkdir -p csv
CMD ["node", "./dist/index.mjs"]
