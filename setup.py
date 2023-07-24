#!/usr/bin/env python
"""
Setup script
"""
import os
import sys

MAIN_DIR = os.path.dirname(os.path.realpath(sys.argv[0]))
PKG_DIR = os.path.join(MAIN_DIR, "src")
sys.path.insert(0, PKG_DIR)

from distutils.core import setup  # noqa
from glob import glob
from src.FedoraReview import __version__  # noqa


def list_files_in_dir(dir_, extension, recursive=False):
    """Return recursive listing of all regular files under dir."""
    file_list = []
    for filename in os.listdir(os.path.join(MAIN_DIR, dir_)):
        filepath = os.path.join(MAIN_DIR, dir_, filename)
        if recursive and os.path.isdir(filepath) and not os.path.islink(filepath):
            file_list += list_files_in_dir(os.path.join(dir_, filename), extension, recursive)
        if filename.endswith(extension) and os.path.isfile(filepath) and not os.path.islink(filepath):
            file_list.append(os.path.join(dir_, filename))
    return file_list


setup(
    name="fedora-review",
    description="Tools to help review packages for inclusion in Fedora",
    data_files=[
        ("/usr/share/man/man1/", ["fedora-review.1", "fedora-create-review.1"]),
        ("/usr/share/fedora-review/scripts", list_files_in_dir("scripts", ".sh")),
        ("/usr/share/fedora-review/plugins", list_files_in_dir("plugins", ".py")),
        ("/usr/share/fedora-review/test",
         # [f for f in glob("test/**", recursive=True) if os.path.isfile(f)]),
         list_files_in_dir("test", "", recursive=True)),
        ("/usr/share/fedora-review/", list_files_in_dir(".", ".conf")),
    ],
    version=__version__,
    license="GPL-2.0-or-later",
    download_url="https://releases.pagure.org/FedoraReview/",
    url="https://pagure.io/FedoraReview/",
    package_dir={"FedoraReview": "src/FedoraReview"},
    packages=["FedoraReview"],
    package_data={"": ["*.tmpl", "version"]},
    scripts=["src/fedora-review", "src/fedora-create-review", "koji-download-scratch"],
    maintainer="fedora-review maintainers",
    maintainer_email="fedorareview@lists.fedorahosted.org",
)
