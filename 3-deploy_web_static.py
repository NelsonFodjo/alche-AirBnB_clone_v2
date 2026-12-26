#!/usr/bin/python3
"""Creates and distributes a web_static archive to target web servers."""
import os
from datetime import datetime
from fabric.api import env, local, put, run, runs_once, settings

env.hosts = ["18.233.166.21", "54.164.53.45"]


@runs_once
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

    with settings(warn_only=True):
        if put(archive_path, remote_tmp).failed:
            return False
        commands = [
            "rm -rf {0}",
            "mkdir -p {0}",
            "tar -xzf {1} -C {0}/",
            "rm {1}",
            "mv {0}/web_static/* {0}/",
            "rm -rf {0}/web_static",
            "rm -rf /data/web_static/current",
            "ln -s {0}/ /data/web_static/current",
        ]
        for command in commands:
            if run(command.format(release_dir, remote_tmp)).failed:
                return False

    print("New version deployed!")
    return True


def deploy():
    """Create an archive and deploy it to all target web servers."""
    archive_path = do_pack()
    if not archive_path:
        return False
    return do_deploy(archive_path)
