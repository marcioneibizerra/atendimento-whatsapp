#!/bin/sh

DATA=$(date +"%Y-%m-%d_%H-%M-%S")

ARQUIVO="/backups/n8n_backup_$DATA.tar.gz"

echo "Iniciando backup do n8n..."

tar -czf $ARQUIVO /home/node/.n8n

echo "Backup finalizado: $ARQUIVO"