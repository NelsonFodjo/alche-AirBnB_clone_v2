#!/usr/bin/env bash
# Sets up Nginx and /data/web_static directories/symlink for static deployment

if ! command -v nginx >/dev/null 2>&1; then
    apt-get -y update
    apt-get -y install nginx
fi

mkdir -p /data/web_static/releases/test /data/web_static/shared

cat <<'HTML' >/data/web_static/releases/test/index.html
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
HTML

ln -sf /data/web_static/releases/test /data/web_static/current
chown -R ubuntu:ubuntu /data/

NGINX_CFG="/etc/nginx/sites-available/default"
if ! grep -q "location /hbnb_static/" "$NGINX_CFG"; then
    sed -i 's|location / {|location /hbnb_static/ {\n        alias /data/web_static/current/;\n    }\n\n    location / {|' "$NGINX_CFG"
fi

service nginx restart || true
exit 0
