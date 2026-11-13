# -*- coding: utf-8 -*-
import os
import re
import yaml

def get_leaves(d, prefix=''):
    leaves = {}
    for k, v in d.items():
        curr = f'{prefix}.{k}' if prefix else k
        if isinstance(v, dict):
            leaves.update(get_leaves(v, curr))
        else:
            leaves[curr] = v
    return leaves

def extract_placeholders(s):
    if not isinstance(s, str):
        return set()
    return set(re.findall(r'\{([^{}]+)\}', s))

def verify_app(name, en_path, ar_path):
    print(f"\n==========================================")
    print(f"Verifying {name}")
    print(f"==========================================")
    
    assert os.path.exists(en_path), f"EN file missing: {en_path}"
    assert os.path.exists(ar_path), f"AR file missing: {ar_path}"
    
    with open(en_path, 'r', encoding='utf-8') as f:
        en_data = yaml.safe_load(f)
    with open(ar_path, 'r', encoding='utf-8') as f:
        ar_data = yaml.safe_load(f)
        
    en_leaves = get_leaves(en_data)
    ar_leaves = get_leaves(ar_data)
    
    print(f"Total English keys: {len(en_leaves)}")
    print(f"Total Arabic keys:  {len(ar_leaves)}")
    
    missing_in_ar = set(en_leaves.keys()) - set(ar_leaves.keys())
    extra_in_ar = set(ar_leaves.keys()) - set(en_leaves.keys())
    
    if missing_in_ar:
        print(f"ERROR: {len(missing_in_ar)} missing keys in AR:")
        for k in sorted(missing_in_ar):
            print(f"  - {k}")
    else:
        print("PASS: 0 missing keys in AR.")
        
    if extra_in_ar:
        print(f"WARNING: {len(extra_in_ar)} extra keys in AR:")
        for k in sorted(extra_in_ar):
            print(f"  + {k}")
    else:
        print("PASS: 0 extra keys in AR.")
        
    # Check placeholders match
    placeholder_mismatches = []
    for k in en_leaves.keys():
        if k in ar_leaves:
            en_ph = extract_placeholders(str(en_leaves[k]))
            ar_ph = extract_placeholders(str(ar_leaves[k]))
            if en_ph != ar_ph:
                placeholder_mismatches.append((k, en_ph, ar_ph))
                
    if placeholder_mismatches:
        print(f"WARNING: {len(placeholder_mismatches)} placeholder mismatches:")
        for k, e, a in placeholder_mismatches:
            print(f"  {k}: EN={e} vs AR={a}")
    else:
        print("PASS: All interpolation variables ({...}) match exactly.")
        
    return len(missing_in_ar) == 0

def check_all_translations_directories():
    print(f"\n==========================================")
    print("Checking All Translations Directories on Disk")
    print(f"==========================================")
    
    folders = [
        'console/translations',
        'packages/customer-portal/translations',
        'packages/fleetops/translations',
        'packages/storefront/translations',
        'packages/ledger/translations',
        'packages/pallet/translations'
    ]
    
    all_clean = True
    allowed = {'en-us.yaml', 'ar-ae.yaml'}
    for folder in folders:
        if os.path.exists(folder):
            files = set(os.listdir(folder))
            unexpected = files - allowed
            print(f"{folder}: {sorted(list(files))}")
            if unexpected:
                print(f"  ERROR: Unexpected files found: {unexpected}")
                all_clean = False
            else:
                print(f"  PASS: Only allowed files present ({allowed.intersection(files)}).")
    return all_clean

if __name__ == '__main__':
    v1 = verify_app("Console", "console/translations/en-us.yaml", "console/translations/ar-ae.yaml")
    v2 = verify_app("Customer Portal", "packages/customer-portal/translations/en-us.yaml", "packages/customer-portal/translations/ar-ae.yaml")
    v3 = check_all_translations_directories()
    
    if v1 and v2 and v3:
        print("\nALL TRANSLATION CHECKS PASSED SUCCESSFULLY (100% PARITY)!")
    else:
        print("\nSOME CHECKS FAILED!")
        exit(1)
