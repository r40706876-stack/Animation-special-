cd /home/claude/w/da/pub; rm -rf da3d; cp -r /home/claude/ns/da3d da3d; rm -rf da3d/__pycache__; git add -A; git -c user.name=claude -c user.email=noreply@anthropic.com commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>"; git push -q origin HEAD 2>&1 | grep -v remote | tail -3
