FROM node:24-bookworm-slim

WORKDIR /app

COPY package.json package.json
COPY src src

EXPOSE 9080

CMD ["npm", "run", "start"]
