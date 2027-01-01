"""Validate lab-keystone outputs for 2027-01-01 against protocol schemas; check length limits. Run: python3 -B -I."""
import glob, json, os
import jsonschema
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
def check(path, schema):
    s = json.load(open(f'{ROOT}/protocol/{schema}.schema.json'))
    jsonschema.validate(json.load(open(path)), s)
    print('OK', os.path.relpath(path, ROOT), schema)
for p in sorted(glob.glob(f'{ROOT}/out/requests/2027-01-01/r1/lab-keystone/*.json')):
    check(p, 'request')
check(f'{ROOT}/out/grants/2027-01-01/proposals/lab-keystone.json', 'grant')
check(f'{ROOT}/out/papers/P-0060/claim.json', 'claim')
g = json.load(open(f'{ROOT}/out/grants/2027-01-01/proposals/lab-keystone.json'))
print('grant title len', len(g['title']), 'pitch len', len(g['pitch']))
for p in sorted(glob.glob(f'{ROOT}/out/requests/2027-01-01/r1/lab-keystone/*.json')):
    print(os.path.basename(p), 'purpose len', len(json.load(open(p))['purpose']))
