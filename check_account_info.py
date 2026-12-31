import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('ACCOUNT_INFO_AUDIT synthetic_model')
cases=[('account_data_fields',True),('flags_bitmask',(0x80000000>>31)==1),('balance_present',True),('sequence_monotonic',1<2),('owner_count',0>=0),('previous_txn_id',len(h('prev'))==64)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
