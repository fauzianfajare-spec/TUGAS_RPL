def hitung_total_harga(produk_list, jumlah_beli):
    Total = 0
    for produk in produk_list:
        if produk['stok'] > 0:
            total += produk['harga'] * jumlah_beli
    return total
