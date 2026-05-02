# Monitoring & Backup Agent

Lightweight Linux agent for system monitoring and automated backups using rsync over SSH.

## 📌 Overview

This project provides a simple infrastructure toolkit composed of:

- 📊 System monitoring agent (Python)
- 💾 Automated backup system (Bash + rsync)
- ⚙️ systemd services for scheduling and automation

Designed to simulate a real-world environment for managing Linux clients.

---

## 🚀 Features

### Monitoring
- CPU and RAM usage tracking
- Host status (online/offline)
- Error/log tracking
- Simple web interface for visualization

### Backup
- Automatic sync on login
- Periodic backups via systemd timer
- Backup on shutdown
- Efficient file sync using `rsync`
- Excludes unnecessary files (cache, downloads, etc.)
- Desktop notifications (optional)

### System Integration
- systemd `.service` and `.timer` units
- Locking mechanism to prevent concurrent execution
- I/O priority control using `ionice`

---

## 🧱 Project Structure

monitoring-backup-agent/
├── monitor/ # Python monitoring system
├── backup/ # Backup scripts
│ └── cloud-rsync.sh
├── systemd/ # systemd service and timer units
├── server/ # Simple backend / API (if applicable)
├── README.md
└── LICENSE

---

## ⚙️ Requirements

- Linux (tested on Ubuntu)
- `rsync`
- `ssh`
- `systemd`
- `python3`

Optional:
- `notify-send` (for desktop notifications)

---

## 🔧 Installation

### 1. Clone repository

```bash
git clone https://github.com/your-username/monitoring-backup-agent.git
cd monitoring-backup-agent
```

##  Instalation Dependencies

- sudo apt install rsync openssh-client
 
## Setup Backup Script

- chmod +x backup/cloud-rsync.sh
- sudo cp backup/cloud-rsync.sh /usr/local/bin/

## Setup Systemd Services

- sudo cp systemd/*.service /etc/systemd/system/
- sudo cp systemd/*.timer /etc/systemd/system/

- sudo systemctl daemon-reexec
- sudo systemctl daemon-reload

- sudo systemctl enable --now your-timer.timer

## Manual run

```bash
cloud-rsync.sh login
cloud-rsync.sh periodic
cloud-rsync.sh shutdown
```

## Configuration

You can override default values using environment variables:
export BACKUP_SERVER="your-server.local"