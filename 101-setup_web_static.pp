# Provisions web servers for web_static deployment using Puppet

package { 'nginx':
  ensure => installed,
}

file { ['/data', '/data/web_static', '/data/web_static/releases', '/data/web_static/shared', '/data/web_static/releases/test']:
  ensure  => directory,
  owner   => 'ubuntu',
  group   => 'ubuntu',
  recurse => true,
}

file { '/data/web_static/releases/test/index.html':
  ensure  => file,
  owner   => 'ubuntu',
  group   => 'ubuntu',
  content => "<html>\n  <head>\n  </head>\n  <body>\n    Holberton School\n  </body>\n</html>\n",
  require => File['/data/web_static/releases/test'],
}

file { '/data/web_static/current':
  ensure  => link,
  target  => '/data/web_static/releases/test',
  owner   => 'ubuntu',
  group   => 'ubuntu',
  force   => true,
  require => File['/data/web_static/releases/test/index.html'],
}

exec { 'configure_nginx_hbnb_static':
  command => "/bin/sed -i 's|location / {|location /hbnb_static/ {\n        alias /data/web_static/current/;\n    }\n\n    location / {|' /etc/nginx/sites-available/default",
  unless  => "/bin/grep -q 'location /hbnb_static/' /etc/nginx/sites-available/default",
  require => Package['nginx'],
  notify  => Service['nginx'],
}

service { 'nginx':
  ensure    => running,
  enable    => true,
  require   => Package['nginx'],
}
