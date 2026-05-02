#!/bin/bash

# cloud-rsync.sh
# Copyright (c) 2026 Guilherme Souza
# Licensed under the MIT License.
# see LICENSE file in project root for full license information
# Simple user directory backup using rsync over SSH

command -v rsync >/dev/null 2>&1 || { echo "rsync não encontrado"; exit 1; }


USERNAME="$USER"
MODE="$1"

LOCAL="/home/$USERNAME"
REMOTE="/home/$USERNAME"

USERID=$(id -u "$USERNAME")

SERVER=${BACKUP_SERVER:-"backup-server.local"}
FLAG="$LOCAL/.backup_synced"
STATUS_FILE="/var/tmp/backup.status"
EXCLUDED_USERS_REGEX="^(root|lightdm)$"

[[ "$USERNAME" =~ $EXCLUDED_USERS_REGEX ]] && exit 0

# ignora arquivos inuteis
EXCLUDES=(
	--exclude=.cache 
	--exclude=Downloads 
)

RSYNC_CMD=(rsync -rltD -av --progress --no-g 
-e "ssh -o GSSAPIAuthentication=yes" 
--modify-window=1 
"${EXCLUDES[@]}"
)
# Função para notificar o usuário 	
msg(){
    if ! command -v notify-send >/dev/null 2>&1; then
        return
    fi
	
	local user="$USERNAME"
	local uid="$USERID"
    if [ ! -S "/run/user/$uid/bus" ]; then
        return
    fi
    DISPLAY=:0 notify-send -r 5555 -u low -t 4000 --transient "Sincronização" "$1"
}


if [ "$MODE" = "login" ]; then
	if [ ! -f "$FLAG" ]; then
		msg "Baixando arquivos... Não desligue o computador!"

		ionice -c 3 "${RSYNC_CMD[@]}" "$USERNAME@$SERVER:$REMOTE/" "$LOCAL/"

		if [ $? -eq 0 ]; then
			touch "$FLAG"
			echo "status=ok" > "$STATUS_FILE"
			echo "timestamp=$(date +%s)" >> "$STATUS_FILE"
			msg "Arquivos baixados."
		else
			echo "status=error" > "$STATUS_FILE"
			echo "timestamp=$( date +%s)" >> "$STATUS_FILE"
			msg "Erro na sincronização inicial!"
			exit 1
		fi
	else
		msg "Arquivos já sincronizados!"
	fi
elif [[ "$MODE" == "periodic" || "$MODE" == "shutdown" ]]; then
	msg "Backup em andamento..."
	
	if ionice -c 3 "${RSYNC_CMD[@]}" "$LOCAL/" "$USERNAME"@"$SERVER":"$REMOTE/"; then
		echo "status=ok" > "$STATUS_FILE"
		echo "timestamp=$(date +%s)" >> "$STATUS_FILE"
		msg "Backup finalizado."
	else
		echo "status=error" > "$STATUS_FILE"
		echo "timestamp=$( date +%s)" >> "$STATUS_FILE"
	fi
else 
	exit 0
fi
