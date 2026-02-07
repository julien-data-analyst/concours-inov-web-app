# ---------- Étape 1 : build ----------
FROM node:20-alpine AS build

WORKDIR /app

# Installer les dépendances
COPY package.json package-lock.json ./
RUN npm ci

# Copier le reste du code
COPY . .

CMD ["npm", "run", "dev", "--", "--host"]