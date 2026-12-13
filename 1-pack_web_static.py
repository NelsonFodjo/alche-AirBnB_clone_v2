#!/usr/bin/python3
"""Generates a .tgz archive from the contents of the web_static folder."""
from datetime import datetime
import os
from fabric.api import local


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
