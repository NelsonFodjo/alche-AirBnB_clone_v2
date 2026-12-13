#!/usr/bin/python3
"""Distributes an archive to web servers and updates current symlink."""
import os
from fabric.api import env, put, run

env.hosts = ["18.233.166.21", "54.164.53.45"]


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
