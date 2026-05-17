#!/bin/bash

DATA=$(date +"%Y-%m-%d_%H-%M-%S")

DESTINO="./backups"

mkdir -p $DESTINO

echo "Parando containers..."

docker compose stop n8n

echo "Realizando backup..."

tar -czf "$DESTINO/n8n_backup_$DATA.tar.gz" ./n8n/data

echo "Subindo containers novamente..."

docker compose start n8n

echo "Backup concluído!"