FROM node:18-alpine
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev
COPY server.js handlers.js ./
EXPOSE 80
CMD ["npm", "start"]
