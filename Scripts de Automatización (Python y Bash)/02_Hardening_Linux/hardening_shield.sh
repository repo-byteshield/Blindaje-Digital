#!/bin/bash

# ========================================================================
# SCRIPT DE HARDENING AUTOMATIZADO - BYTE_SHIELD
# Complemento oficial del libro: Blindaje Digital
# ========================================================================

# [REQUISITO]: Ejecutar con privilegios de sudo (root)
if [[ $EUID -ne 0 ]]; then
   echo "[-] Este script debe ser ejecutado como root (use sudo)." 
   exit 1
fi

echo "--- Iniciando Proceso de Blindaje Digital en Linux ---"

# 1. ACTUALIZACIÓN DEL SISTEMA
echo "[+] Actualizando repositorios y paquetes críticos..."
apt-get update && apt-get upgrade -y

# 2. CONFIGURACIÓN DE SSH SEGURO
echo "[+] Asegurando el protocolo SSH..."
# [SUSTITUIR AQUÍ]: Si deseas cambiar el puerto por defecto (22) por uno personalizado.
CP_SSH="/etc/ssh/sshd_config"
sed -i.bak 's/#PermitRootLogin prohibit-password/PermitRootLogin no/' $CP_SSH
sed -i 's/#MaxAuthTries 6/MaxAuthTries 3/' $CP_SSH
sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' $CP_SSH
# Se recomienda usar llaves SSH, pero mantenemos pass por ahora según el libro.

# 3. CONFIGURACIÓN DEL FIREWALL (UFW)
echo "[+] Configurando Firewall (UFW) - Cerrando puertos innecesarios..."
ufw default deny incoming
ufw default allow outgoing
# [SUSTITUIR AQUÍ]: Asegúrate de abrir el puerto que usas para SSH (por defecto 22).
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
echo "y" | ufw enable

# 4. PROTECCIÓN CONTRA ATAQUES DE RED (Sysctl)
echo "[+] Optimizando parámetros del núcleo contra ataques DoS..."
cat <<EOF >> /etc/sysctl.conf
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
net.ipv4.icmp_echo_ignore_broadcasts = 1
net.ipv4.conf.all.accept_source_route = 0
EOF
sysctl -p

# 5. INSTALACIÓN DE FAIL2BAN (Protección contra fuerza bruta)
echo "[+] Instalando Fail2Ban para bloqueo automático de IPs maliciosas..."
apt-get install fail2ban -y
systemctl enable fail2ban
systemctl start fail2ban

echo "--- Blindaje Digital Completado con Éxito por Byte_Shield ---"

