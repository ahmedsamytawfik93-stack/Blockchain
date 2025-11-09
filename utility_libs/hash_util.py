import hashlib
import json

def hash_string_256(string):
    """ Create a SHA-256 hash of a given string.
    
    Args:
        : string: The string to be hashed.
    """
    return hashlib.sha256(string).hexdigest()

def hash_block(block):
    """ Create a SHA-256 hash of a block.
    
    Args:
        : block: The block to be hashed.
    """
    hashable_block = block.__dict__.copy()
    hashable_block['transactions'] = [tx.to_ordered_dict() for tx in hashable_block['transactions']]
    return hash_string_256(json.dumps(hashable_block, sort_keys=True).encode())