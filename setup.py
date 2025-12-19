#!/usr/bin/python
import subprocess
from setuptools import setup, find_packages

with open("README.md", "r") as fh:
   long_description = fh.read()

# get all the git tags from the cmd line that follow our versioning pattern
git_tags = subprocess.Popen(
    ["git", "tag", "--list", "v*[0-9]", "--sort=version:refname"],
    stdout=subprocess.PIPE,
)
tags = git_tags.stdout.read()
git_tags.stdout.close()
tags = tags.decode("utf-8").split("\n")
tags = [t for t in tags if t]
tags.sort()

# PEP 440 won't accept the leading 'v' in tags, so remove it. If no tags are
# available (e.g. isolated build environment without a .git directory), fall
# back to a safe default version instead of ending up with an empty string.
if tags:
    VERSION_FROM_GIT_TAG = tags[-1][1:]
else:
    VERSION_FROM_GIT_TAG = "0.0.0"

setup(
    name="fastpathplanning",
    version=VERSION_FROM_GIT_TAG,  # Required
    setup_requires=["setuptools>=18.0"],
    packages=find_packages(exclude=["notebooks"]),  # Required
    install_requires=[
        "numpy >= 1.17.5",
        "scipy",
        "cvxpy",
        "networkx",
    ],
    description="An algorithm for path planning in sequences of safe boxes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/cvxgrp/fpp.py",
    classifiers=[
        "Programming Language :: Python :: 3",
    ],
    # setuptools/distutils expect a single string for author and author_email.
    # Preserve contributor information by joining multiple names/emails.
    author=", ".join(["Tobia Marcucci", "Parth Nobel"]),
    author_email=", ".join(["tobiam@mit.edu", "ptnobel@stanford.edu"]),
)
