#!/bin/bash
# usage: xfer.sh file...   -> pushes files to branch tmp-xfer
set -e
T=$(grep GITHUB_TOKEN /workspaces/.codespaces/shared/.env | cut -d= -f2-)
rm -rf /tmp/x && mkdir /tmp/x && cp "$@" /tmp/x/ && cd /tmp/x && git init -q && git add . && git -c user.name=lab -c user.email=lab@x commit -qm xfer
git -c credential.helper="!f(){ echo username=x; echo password=$T; };f" push -qf https://github.com/REMAREMA6/video-editing-rules.git HEAD:refs/heads/tmp-xfer && echo pushed
