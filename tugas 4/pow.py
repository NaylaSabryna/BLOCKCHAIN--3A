import time
from block import Block


def proof_of_work(block: Block, difficulty: int):
  target = "0" * difficulty
  start_time = time.time()

  while not block.hash.startswith(target):
    block.nonce += 1
    block.hash = block.calculate_hash()

  end_time = time.time()
  print(" Mining Suara Selesai!")
  print(f"   - Nonce Ditemukan: {block.nonce}")
  print(f"   - Waktu Proses   : {end_time - start_time:.4f} detik")