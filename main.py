STUDENT_NAME = "Ardi Dzarghifari"
STUDENT_NIM = "261011401370"
STUDENT_CLASS = "01TPLE002"


def read_integer(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Input harus bernilai minimal {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Input harus bernilai maksimal {maximum}.")
                continue
            return value
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat.")


def read_float(prompt, minimum=None):
    while True:
        try:
            value = float(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Input harus bernilai minimal {minimum}.")
                continue
            return value
        except ValueError:
            print("Input tidak valid. Masukkan angka.")


def read_positive_float(prompt):
    return read_float(prompt, 0)


def format_rupiah(value):
    return "Rp{:,.0f}".format(value).replace(",", ".")


def print_student_header():
    print("\n=== UAS ALGORITMA ===")
    print(f"Nama  : {STUDENT_NAME}")
    print(f"NIM   : {STUDENT_NIM}")
    print(f"Kelas : {STUDENT_CLASS}")


def matrix_program():
    print("\n=== APLIKASI ANALISIS NILAI MATRIK / ARRAY (CLI) ===")

    rows = read_integer("Masukkan jumlah baris (1-5): ", 1, 5)
    columns = read_integer("Masukkan jumlah kolom (1-5): ", 1, 5)

    matrix = []
    for row in range(rows):
        matrix_row = []
        for column in range(columns):
            value = read_float(f"Input elemen [{row}][{column}]: ")
            matrix_row.append(value)
        matrix.append(matrix_row)

    values = [value for row in matrix for value in row]
    total = sum(values)
    average = total / len(values)
    maximum = max(values)
    minimum = min(values)

    print(
        f"Total = {total:g} | Rata-rata = {average:.2f} "
        f"| Nilai Maksimum = {maximum:g} | Nilai Minimum = {minimum:g}"
    )

    print("\nMatriks:")
    for row in matrix:
        print(" | ".join(f"{value:g}" for value in row))


def cashier_program():
    shopping_items = []

    while True:
        print("\n=== SISTEM KASIR SEDERHANA (TERMINAL) ===")
        print("1. Tambah Item (Nama, Harga, Qty)")
        print("2. Tampilkan Daftar Belanja & Total")
        print("3. Proses Pembayaran & Cetak Struk")
        print("4. Kembali ke Menu Utama")

        choice = read_integer("Pilih menu [1-4]: ", 1, 4)

        if choice == 1:
            name = input("Nama item: ").strip()
            while not name:
                print("Nama item tidak boleh kosong.")
                name = input("Nama item: ").strip()

            price = read_positive_float("Harga satuan: Rp")
            quantity = read_integer("Jumlah/Qty: ", 1)
            shopping_items.append({
                "name": name,
                "price": price,
                "quantity": quantity,
            })
            print("Item berhasil ditambahkan.")

        elif choice == 2:
            display_shopping_list(shopping_items)

        elif choice == 3:
            if not shopping_items:
                print("Belanja masih kosong. Tambahkan item terlebih dahulu.")
                continue

            display_shopping_list(shopping_items)
            total = calculate_total(shopping_items)
            payment = read_positive_float("Masukkan pembayaran: Rp")

            if payment < total:
                print(
                    f"Pembayaran kurang. Kekurangan: "
                    f"{format_rupiah(total - payment)}"
                )
                continue

            print("\n=== STRUK PEMBELIAN ===")
            print("TOKO ALGORITMA")
            print("-" * 40)
            for index, item in enumerate(shopping_items, start=1):
                subtotal = item["price"] * item["quantity"]
                print(
                    f"{index}. {item['name']} | {item['quantity']} x "
                    f"{format_rupiah(item['price'])} | "
                    f"{format_rupiah(subtotal)}"
                )
            print("-" * 40)
            print(f"Total Bayar : {format_rupiah(total)}")
            print(f"Bayar       : {format_rupiah(payment)}")
            print(f"Kembalian   : {format_rupiah(payment - total)}")
            print("Terima kasih!")

            shopping_items.clear()

        elif choice == 4:
            print("Kembali ke menu utama...")
            break


def calculate_total(shopping_items):
    return sum(item["price"] * item["quantity"] for item in shopping_items)


def display_shopping_list(shopping_items):
    print("\nNo | Item | Qty | Harga | Subtotal")
    if not shopping_items:
        print("Daftar belanja masih kosong.")
        return

    for index, item in enumerate(shopping_items, start=1):
        subtotal = item["price"] * item["quantity"]
        print(
            f"{index} | {item['name']} | {item['quantity']} | "
            f"{format_rupiah(item['price'])} | {format_rupiah(subtotal)}"
        )
    print(f"Total Bayar: {format_rupiah(calculate_total(shopping_items))}")


def main():
    print_student_header()
    while True:
        print("\n=== UAS ALGORITMA - MENU UTAMA ===")
        print("1. Program Analisis Nilai Matrik / Array")
        print("2. Sistem Kasir Sederhana")
        print("3. Keluar")

        choice = read_integer("Pilih menu [1-3]: ", 1, 3)
        if choice == 1:
            matrix_program()
        elif choice == 2:
            cashier_program()
        elif choice == 3:
            print("Terima kasih. Program selesai.")
            break


if __name__ == "__main__":
    main()
