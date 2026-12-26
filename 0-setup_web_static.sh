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

rm -rf /data/web_static/current
ln -s /data/web_static/releases/test /data/web_static/current
chown -R ubuntu:ubuntu /data/

cat <<'NGINX' >/etc/nginx/sites-available/default
server {
    listen 80 default_server;
    listen [::]:80 default_server;

    root /var/www/html;
    index index.html index.htm index.nginx-debian.html;
    server_name _;

    location /hbnb_static/ {
        alias /data/web_static/current/;
    }

    location / {
        try_files $uri $uri/ =404;
    }
}
NGINX

service nginx restart
exit 0
