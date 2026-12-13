#!/usr/bin/python3
"""Creates and distributes a web_static archive to target web servers."""
import os
from datetime import datetime
from fabric.api import env, local, put, run

env.hosts = ["18.233.166.21", "54.164.53.45"]


def do_pack():
    """Pack web_static into versions/web_static_<timestamp>.tgz."""
    if not os.path.exists("versions"):
        os.makedirs("versions")

    now = datetime.now()
    timestamp = now.strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(timestamp)

    local("tar -cvzf {} web_static".format(archive_path))
    if os.path.exists(archive_path):
        return archive_path
    return None


def do_deploy(archive_path):
    """Upload, extract, and link a web_static archive on remote hosts."""
    if not archive_path or not os.path.exists(archive_path):
        return False

    filename = os.path.basename(archive_path)
    name_no_ext = os.path.splitext(filename)[0]
    remote_tmp = "/tmp/{}".format(filename)
    release_dir = "/data/web_static/releases/{}".format(name_no_ext)

    if put(archive_path, remote_tmp).failed:
        return False
    if run("mkdir -p {}".format(release_dir)).failed:
        return False
    if run("tar -xzf {} -C {}/".format(remote_tmp, release_dir)).failed:
        return False
    if run("rm {}".format(remote_tmp)).failed:
        return False
    if run("mv {0}/web_static/* {0}/".format(release_dir)).failed:
        return False
    if run("rm -rf {}/web_static".format(release_dir)).failed:
        return False
    if run("rm -rf /data/web_static/current").failed:
        return False
    if run("ln -s {}/ /data/web_static/current".format(release_dir)).failed:
        return False

    return True


def deploy():
    """Create an archive and deploy it to all target web servers."""
    archive_path = do_pack()
    if not archive_path:
        return False
    return do_deploy(archive_path)
