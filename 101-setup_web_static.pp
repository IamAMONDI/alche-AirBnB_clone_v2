# Sets up web servers for the deployment of web_static

exec { 'apt-update':
  command => 'apt-get update -y',
  path    => ['/usr/bin', '/usr/sbin', '/bin', '/sbin'],
}

package { 'nginx':
  ensure  => installed,
  require => Exec['apt-update'],
}

file { [
  '/data',
  '/data/web_static',
  '/data/web_static/releases',
  '/data/web_static/shared',
  '/data/web_static/releases/test',
]:
  ensure  => 'directory',
  owner   => 'ubuntu',
  group   => 'ubuntu',
  mode    => '0755',
  require => Package['nginx'],
}

$html_content = '<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
'

file { '/data/web_static/releases/test/index.html':
  ensure  => 'file',
  content => $html_content,
  owner   => 'ubuntu',
  group   => 'ubuntu',
  mode    => '0644',
  require => File['/data/web_static/releases/test'],
}

file { '/data/web_static/current':
  ensure  => 'link',
  target  => '/data/web_static/releases/test',
  force   => true,
  owner   => 'ubuntu',
  group   => 'ubuntu',
  require => File['/data/web_static/releases/test/index.html'],
}

exec { 'chown-data':
  command => 'chown -R ubuntu:ubuntu /data/',
  path    => ['/usr/bin', '/usr/sbin', '/bin', '/sbin'],
  require => File['/data/web_static/current'],
}

$nginx_config = 'server {
    listen 80 default_server;
    listen [::]:80 default_server;
    add_header X-Served-By $hostname;
    root /var/www/html;
    index index.html index.htm index.nginx-debian.html;

    location /hbnb_static/ {
        alias /data/web_static/current/;
    }

    location /redirect_me {
        return 301 https://youtube.com;
    }

    error_page 404 /404.html;
    location = /404.html {
        internal;
    }
}
'

file { '/etc/nginx/sites-available/default':
  ensure  => 'file',
  content => $nginx_config,
  owner   => 'root',
  group   => 'root',
  mode    => '0644',
  require => Package['nginx'],
}

exec { 'nginx-restart':
  command => 'service nginx restart',
  path    => ['/usr/bin', '/usr/sbin', '/bin', '/sbin'],
  require => [
    File['/etc/nginx/sites-available/default'],
    Exec['chown-data'],
  ],
}
