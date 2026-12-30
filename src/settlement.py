"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L0CC84CFE_SOURCE_PUBLIC_OWNERS_PR_MERGED_CHANGE.b_JY2L7XD3GD6CCBUN'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
