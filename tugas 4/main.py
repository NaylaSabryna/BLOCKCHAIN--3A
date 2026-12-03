import time
from block import Block
from pow import proof_of_work
from pos import proof_of_stake
from vote_status import VoteStatus

class Blockchain:
    def __init__(self, difficulty: int):
        self.chain = []
        self.difficulty = difficulty
        self.create_genesis_block()

    def create_genesis_block(self):
        # Membuat Genesis Block (Blok Pertama)
        genesis_data = {
            "message": "Genesis Block - Sistem Pemilu Dimulai",
            "status": VoteStatus.CREATED.name
        }
        genesis_block = Block(0, genesis_data, "0")
        self.chain.append(genesis_block)

    def get_latest_block(self) -> Block:
        return self.chain[-1]

    def add_block(self, new_data: dict):
        previous_block = self.get_latest_block()
        new_block = Block(
            index=len(self.chain),
            data=new_data,
            previous_hash=previous_block.hash
        )
        return new_block


if __name__ == "__main__":
    print("==================================================")
    print("     SIMULASI BLOCKCHAIN E-VOTING (END-TO-END)    ")
    print("==================================================")

    # 1. Inisialisasi Blockchain dengan tingkat kesulitan PoW = 3
    my_blockchain = Blockchain(difficulty=3)
    print(f"[1] Genesis Block dibuat. Status: {VoteStatus.CREATED.name} (Nilai: {VoteStatus.CREATED.value})\n")

    # 2. Simulasi Pemilih Memberikan Suara
    print("--- 2. PROSES PEMILIHAN (VOTING) ---")
    vote_data = {
        "voter_id": "NIK_327401...",
        "candidate": "Paslon Nomor 01",
        "status": VoteStatus.VOTED.name
    }
    
    # Buat blok baru berdasarkan suara pemilih
    new_vote_block = my_blockchain.add_block(vote_data)
    print(f"Suara diterima dari pemilih. Status blok: {VoteStatus.VOTED.name} (Nilai: {VoteStatus.VOTED.value})")

    # 3. Proses Proof of Work (Mining Suara)
    print("\n--- 3. PROSES MINING (Proof of Work) ---")
    proof_of_work(new_vote_block, my_blockchain.difficulty)
    # Perbarui status setelah di-mine
    new_vote_block.data["status"] = VoteStatus.MINED_POW.name
    print(f"Status diperbarui menjadi: {VoteStatus.MINED_POW.name} (Nilai: {VoteStatus.MINED_POW.value})")

    # 4. Proses Proof of Stake (Validasi oleh Validator TPS)
    print("\n--- 4. PROSES VALIDASI (Proof of Stake) ---")
    validators_pool = {
        "Validator_TPS_01": 15,
        "Validator_TPS_02": 35,
        "Validator_TPS_03": 50
    }
    selected_validator = proof_of_stake(validators_pool)
    print(f"Validator terpilih untuk verifikasi: {selected_validator}")
    
    new_vote_block.data["validator"] = selected_validator
    new_vote_block.data["status"] = VoteStatus.VALIDATED_POS.name
    print(f"Status diperbarui menjadi: {VoteStatus.VALIDATED_POS.name} (Nilai: {VoteStatus.VALIDATED_POS.value})")

    # Masukkan blok yang sudah valid ke dalam rantai blockchain
    my_blockchain.chain.append(new_vote_block)

    # 5. Proses Rekapitulasi & Verifikasi Akhir
    print("\n--- 5. REKAPITULASI DAN VERIFIKASI AKHIR ---")
    new_vote_block.data["status"] = VoteStatus.IN_RECAP.name
    print(f"-> Masuk ke tahap: {VoteStatus.IN_RECAP.name} (Nilai: {VoteStatus.IN_RECAP.value})")
    
    time.sleep(1) # Simulasi proses rekapitulasi
    new_vote_block.data["status"] = VoteStatus.FINAL_COUNT.name
    print(f"-> Masuk ke tahap: {VoteStatus.FINAL_COUNT.name} (Nilai: {VoteStatus.FINAL_COUNT.value})")

    time.sleep(1)
    new_vote_block.data["status"] = VoteStatus.VERIFIED.name
    print(f"-> Hasil akhir: {VoteStatus.VERIFIED.name} (Nilai: {VoteStatus.VERIFIED.value}) - Suara Sah!")

    print("\n==================================================")
    print("      SIMULASI SELESAI & SELURUH BLOK AMAN        ")
    print("==================================================")