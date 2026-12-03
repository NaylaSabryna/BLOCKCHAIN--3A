from enum import Enum


class VoteStatus(Enum):
  CREATED = 1  # Kotak suara TPS dibuka
  VOTED = 2  # Pemilih telah memberikan suara
  MINED_POW = 3  # Blok suara berhasil di-mine (PoW)
  VALIDATED_POS = 4  # Divalidasi oleh Validator TPS (PoS)
  IN_RECAP = 5  # Dalam proses rekapitulasi bertingkat
  FINAL_COUNT = 6  # Masuk ke penghitungan akhir
  VERIFIED = 7  # Hasil suara diverifikasi & sah