# Lab Docker Compose — Application multi-conteneurs

## Architecture
Web (Node.js / Express, port 8080) → API (Flask, port 5000) → PostgreSQL 15.
Les trois services partagent le réseau bridge appnet. La base n'est pas publiée sur l'hôte et utilise le volume pgdata.

## Prérequis et lancement
Installer Docker Desktop (Windows/macOS) ou Docker Engine + plugin Compose v2 (Linux).
Extraire le ZIP et ouvrir un terminal dans le dossier contenant docker-compose.yml.

```bash
docker compose config
docker compose up --build -d
docker compose ps
docker compose logs api
```

Ouvrir :
- http://localhost:8080 : Hello from the Web container!
- http://localhost:5000 : message JSON de l'API.
- http://localhost:5000/data : version réelle de PostgreSQL.
- http://localhost:8080/data : appel de l'API depuis le serveur Web.
- http://localhost:5000/hello : route ajoutée dans l'étape de mise à jour.

Attendre que les services soient prêts. En cas de conflit, libérer les ports 8080 et 5000.
Le démarrage de l'API attend le healthcheck PostgreSQL, puis le Web attend celui de l'API.

## Cycle de vie

```bash
docker compose logs -f
docker compose stop
docker compose start
docker compose down
```

## Persistance
Après avoir relancé avec docker compose up -d :

```bash
docker compose exec db psql -U postgres -c "CREATE TABLE IF NOT EXISTS test(id SERIAL PRIMARY KEY, name TEXT);"
docker compose exec db psql -U postgres -c "INSERT INTO test(name) VALUES('Docker');"
docker compose down
docker compose up -d
docker compose exec db psql -U postgres -c "SELECT * FROM test;"
```

La ligne Docker doit rester présente. Ne pas utiliser down -v sauf si vous souhaitez effacer les données.

## Reconstruction
La route /hello est déjà intégrée au code final.
Après modification de api/app.py :
```bash
docker compose build api
docker compose up -d api
docker compose build --no-cache web
docker compose up -d web
```

## Scaling
Le port hôte fixe 8080 ne peut pas être partagé par trois conteneurs. La configuration alternative attribue un port hôte libre à chaque instance Web.
```bash
docker compose down
docker compose -f docker-compose.scale.yml up -d --build --scale web=3
docker compose -f docker-compose.scale.yml ps
docker compose -f docker-compose.scale.yml port --index 1 web 80
docker compose -f docker-compose.scale.yml port --index 2 web 80
docker compose -f docker-compose.scale.yml port --index 3 web 80
```
Ouvrir chaque port retourné dans le navigateur. Aucun load balancer n'est fourni.
Retour au mode normal :
```bash
docker compose -f docker-compose.scale.yml down
docker compose up -d
```
<img width="299" height="112" alt="image" src="https://github.com/user-attachments/assets/0faaa2d8-8c7f-4f8c-836c-93169696fd57" />
<img width="330" height="104" alt="image" src="https://github.com/user-attachments/assets/71f8b369-5ccd-484a-af0c-e7465a403d03" />



