import hashlib


def calculate_hash(data: str) -> str:
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


data_1 = "BATCH-001|Coffee Arabica|100kg"

hash_1 = calculate_hash(data_1)

print("Data :", data_1)
print("Hash :", hash_1)


data_2 = "BATCH-001|Coffee Arabica|101kg"

hash_2 = calculate_hash(data_2)

print("\nData :", data_2)
print("Hash :", hash_2)

print("\nApakah hash sama?", hash_1 == hash_2)