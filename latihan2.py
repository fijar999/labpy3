# menghitung laba

modal_awal = 100000000 
total_laba = 0
laba_per_bulan = [
    0.0,
    0.0,
    0.1,
    0.1,
    0.5,
    0.5,
    0.5,
    0.2,
] 

for bulan in range(1, 9):
    if bulan <= 2:
        laba = 0
    elif bulan <= 4:
        laba = modal_awal * 0.1
    elif bulan <= 7:
        laba = modal_awal * 0.5
    else:
        laba = modal_awal * 0.2

    laba_per_bulan.append(laba)
    total_laba += laba
    print(f"laba bulan ke- {bulan} sebesar: {int(laba)}")

print(f"Total laba adalah: {int(total_laba)}")