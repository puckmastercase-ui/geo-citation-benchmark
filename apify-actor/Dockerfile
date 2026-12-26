FROM apify/actor-node:20

COPY package*.json ./
RUN npm install --omit=dev --audit=false --fund=false

COPY .actor ./.actor
COPY src ./src
COPY README.md ./

CMD ["npm", "start"]
