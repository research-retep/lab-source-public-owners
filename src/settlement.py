"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L0CC84CFE_SOURCE_PUBLIC_OWNERS_PR_MERGED_CHANGE.a_F5LO67DPT67W2WZ5'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
