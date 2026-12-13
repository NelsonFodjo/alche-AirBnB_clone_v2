#!/usr/bin/python3
"""Deletes out-of-date web_static archives locally and on web servers."""
from fabric.api import env, lcd, local, run

env.hosts = ["18.233.166.21", "54.164.53.45"]


def do_clean(number=0):
    """Keep most recent `number` archives (0 or 1 keeps 1) and remove rest."""
    keep = int(number)
    if keep < 0:
        keep = 0
    skip = 1 if keep in (0, 1) else keep

    with lcd("versions"):
        local(
            "ls -1t web_static_*.tgz 2>/dev/null | tail -n +{} | "
            "xargs -r rm -rf".format(skip + 1)
        )

    run(
        "ls -1dt /data/web_static/releases/web_static_* 2>/dev/null | "
        "tail -n +{} | xargs -r rm -rf".format(skip + 1)
    )
