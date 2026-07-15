#!/usr/bin/env python3
"""Quick validation for Codex Skill repository structure."""
import os
import sys

required_paths = [
    'skills/event-ops-playbook/SKILL.md',
    'agents/openai.yaml',
    'assets/templates/event-brief.md',
    'assets/templates/run-of-show.md',
    'assets/templates/post-event-review.md',
    'CONTRIBUTING.md',
    'CODE_OF_CONDUCT.md',
]

missing = []
for p in required_paths:
    if not os.path.exists(p):
        missing.append(p)

if missing:
    print('Missing required files:')
    for m in missing:
        print(' -', m)
    sys.exit(2)

print('Structure check passed.')
