#!/usr/bin/env python3
# CI Rescue rehearsal sample: deliberate off-by-one defect.
def expected_value():
    return 42

def actual_value():
    return 41

if __name__ == '__main__':
    got = actual_value()
    want = expected_value()
    assert got == want, f'expected {want}, got {got}'
    print('Rehearsal CI check passed')
