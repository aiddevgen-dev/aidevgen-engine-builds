"""Show what the launcher found on this machine, from the output of `aidevgen --dothemath --json`.

Only the facts of the machine and the recommended setup's name are printed. The speed estimates in the
output are left out on purpose: a build machine's numbers say nothing about a real device.
Ends with an error when the launcher gave no list of setups, or saw no memory or no processor cores.
"""
import json
import sys

found = None
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    line = line.strip()
    if not line.startswith('{'):
        continue
    try:
        event = json.loads(line)
    except ValueError:
        continue
    if event.get('event') == 'choices':
        found = event

if found is None:
    sys.exit('the launcher printed no list of setups')
pc = found.get('pc', {})
print('the launcher saw:', json.dumps(pc))
rows = found.get('setups', [])
print('setups offered:', len(rows))
for row in rows:
    if row.get('recommended'):
        print('recommended:', row.get('model'), '|', row.get('where'), '|', row.get('profile'), '| answer:', row.get('answer'))
if not pc.get('ram_gb') or not pc.get('cores'):
    sys.exit('the launcher did not see the memory or the processor cores of this machine')
if not rows:
    sys.exit('the launcher offered no setup')
