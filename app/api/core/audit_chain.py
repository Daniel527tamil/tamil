import hashlib
import json
from datetime import datetime

CHAIN = []

def create_block(data, previous_hash="0"):

    block = {
        "index": len(CHAIN) + 1,
        "timestamp": datetime.now().isoformat(),
        "data": data,
        "previous_hash": previous_hash
    }

    block_string = json.dumps(block, sort_keys=True).encode()
    block["hash"] = hashlib.sha256(block_string).hexdigest()

    return block

def add_block(data):

    prev_hash = CHAIN[-1]["hash"] if CHAIN else "0"

    block = create_block(data, prev_hash)

    CHAIN.append(block)

    return block

def verify_chain():

    for i in range(1, len(CHAIN)):

        current = CHAIN[i]
        previous = CHAIN[i - 1]

        expected_hash = hashlib.sha256(
            json.dumps({
                "index": current["index"],
                "timestamp": current["timestamp"],
                "data": current["data"],
                "previous_hash": current["previous_hash"]
            }, sort_keys=True).encode()
        ).hexdigest()

        if current["hash"] != expected_hash:
            return False

        if current["previous_hash"] != previous["hash"]:
            return False

    return True