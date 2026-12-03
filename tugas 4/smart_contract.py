import hashlib
import time

class BlockPoW:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(value.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        start_time = time.time()
        
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
            
        duration = time.time() - start_time
        print(f"[PoW] Block #{self.index} berhasil ditambang!")
        print(f"      Hash     : {self.hash}")
        print(f"      Nonce    : {self.nonce}")
        print(f"      Waktu    : {duration:.4f} detik\n")


if __name__ == "__main__":
    print("=== SIMULASI PROOF OF WORK (PoW) ===")
    difficulty_level = 4  # Harus diawali '0000'
    
    genesis_block = BlockPoW(0, "Genesis Block", "0")
    genesis_block.mine_block(difficulty_level)

    block2 = BlockPoW(1, "Transaksi: A kirim 5 BTC ke B", genesis_block.hash)
    block2.mine_block(difficulty_level)