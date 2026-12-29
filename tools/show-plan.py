"""Show what the launcher found on this machine, from the output of `aidevgen --dothemath --json`.

Only the facts of the machine, the graphics cards with their kind, and the recommended setup are
printed. The speed estimates in the output are left out on purpose: a build machine's numbers say
nothing about a real device.

    python show-plan.py plan.log            the plain run: ends with an error when the launcher gave no
                                            list of setups, saw no memory or no processor cores, or
                                            recommended a card type that nobody has run without being asked
    python show-plan.py plan.log asked      a run with --library or --where: the last check is left out
"""
import json
import re
import sys

SPEED = re.compile(r'per second|a second|/s\b', re.I)
asked = len(sys.argv) > 2 and sys.argv[2] == 'asked'

found = None
said = []
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    line = line.strip()
    if not line.startswith('{'):
        continue
    try:
        event = json.loads(line)
    except ValueError:
        continue
    kind = event.get('event')
    if kind == 'choices':
        found = event
    elif kind in ('warning', 'error'):
        said.append(event)

for event in said:
    texts = [str(v) for k, v in event.items() if k != 'event' and isinstance(v, str) and not SPEED.search(v)]
    print('%s: %s' % (event.get('event'), ' | '.join(texts)))

if found is None:
    sys.exit('the launcher printed no list of setups')
pc = found.get('pc', {})
cards = pc.get('cards', [])
print('the launcher saw: memory %s GB, %s cores, drive %s, %d graphics card(s)'
      % (pc.get('ram_gb'), pc.get('cores'), pc.get('drive'), len(cards)))
for card in cards:
    # the two fields of version 1.2.7 are written only when the list holds a card of the new kinds;
    # without them a card is one of the kinds before: its own memory, tested
    print('  card: %s | library: %s | memory GB: %s | usable: %s | shares the memory: %s | tested card type: %s'
          % (card.get('name'), card.get('backend'), card.get('memory_gb'), card.get('usable'),
             card.get('shared_memory', False), card.get('tested', True)))

rows = found.get('setups', [])
untested = [row for row in rows if row.get('untested_card')]
shared = [row for row in rows if row.get('shared_card')]
print('setups offered: %d (on an untested card type: %d, on a card that shares the memory: %d)'
      % (len(rows), len(untested), len(shared)))
if untested:
    print('first setup on an untested card type:', untested[0].get('command'))
recommended = [row for row in rows if row.get('recommended')]
for row in recommended:
    print('recommended:', row.get('model'), '|', row.get('where'), '|', row.get('profile'), '| answer:', row.get('answer'),
          '| untested card type:', bool(row.get('untested_card')), '| command:', row.get('command'))

if not pc.get('ram_gb') or not pc.get('cores'):
    sys.exit('the launcher did not see the memory or the processor cores of this machine')
if not rows:
    sys.exit('the launcher offered no setup')
if not asked and any(row.get('untested_card') for row in recommended):
    sys.exit('the launcher recommended an untested card type although nobody asked for it')
