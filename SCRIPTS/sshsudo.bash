#!/bin/bash

# 1. File Integrity Monitoring (FIM) - 550 / 554
sudo touch /etc/wazuh_demo_test.conf
echo "malicious_config=true" | sudo tee -a /etc/wazuh_demo_test.conf > /dev/null

# 2. SSH Logins (fuerza bruta) - 5710 / 5712
for i in {1..6}; do
    logger -t sshd "Failed password for invalid user admin_demo from 198.51.100.42 port 22$i ssh2"
    sleep 0.5
done

# 3. intentar ser root (sudo) -  5402
echo "[3/3] Triggering Sudo command execution alert..."
sudo ls /root > /dev/null

# Quitar archivos temp  alerta FIM  - Rule 553
sleep 2
sudo rm -f /etc/wazuh_demo_test.conf
