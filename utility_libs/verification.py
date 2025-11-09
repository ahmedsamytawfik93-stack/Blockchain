"""Provides verification helper methods."""

from utility_libs.hash_util import hash_string_256, hash_block
from wallet import Wallet


class Verification:
    @staticmethod
    def validate_proof(transactions, last_hash, proof):
        """ Validate the proof: Does hash(transactions + last_hash + proof) 
        contain 2 leading zeros?

        Args:
            : transactions: The transactions of the block.
            : last_hash: The previous block's hash.
            : proof: The proof number we're testing.
            """
        # Create a string with all the hash inputs
        guess = (str([tx.to_ordered_dict() for tx in transactions]) + str(last_hash) + str(proof)).encode()
        # Create the hash of the previous string 
        guess_hash = hash_string_256(guess)
        # Check if the hash has 2 leading zeros and return the result
        return guess_hash[:2] == '00'

    @classmethod
    def verify_chain(cls, blockchain):
        """ Verify the integrity of the blockchain. """
        for (index,block) in enumerate(blockchain):
            if index == 0:
                continue
            if block.previous_hash != hash_block(blockchain[index - 1]):
                return False
            if not cls.validate_proof(block.transactions[:-1], block.previous_hash, block.proof):
                print("Proof of work is invalid")
                return False
        return True
    
    @staticmethod
    def verify_transaction(transaction, get_balance, check_funds=True):
        """ Verify if a transaction is valid based on the sender's balance.

        Args:
            : transaction: The transaction to be verified.
        """
        if check_funds:
            sender_balance = get_balance(transaction.sender)
            return sender_balance >= transaction.amount and Wallet.verify_transaction(transaction)
        else:
            return Wallet.verify_transaction(transaction)
        
    @classmethod
    def verify_transactions(self, open_transactions, get_balance):
        """ Verify all open transactions. """
        return all([self.verify_transaction(tx, get_balance, False) for tx in open_transactions])