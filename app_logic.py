import math


def format_rupiah(value):
    return "Rp{:,.0f}".format(value).replace(",", ".")


def calculate_total(shopping_items):
    return sum(item["price"] * item["quantity"] for item in shopping_items)


def analyze_matrix(matrix):
    if not matrix or not matrix[0]:
        raise ValueError("Matriks tidak boleh kosong.")
    if len(matrix) > 5 or len(matrix[0]) > 5:
        raise ValueError("Ukuran matriks maksimal 5 x 5.")
    if any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("Semua baris matriks harus memiliki jumlah kolom yang sama.")

    values = [value for row in matrix for value in row]
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Semua elemen matriks harus berupa angka yang valid.")

    total = sum(values)
    return {
        "total": total,
        "average": total / len(values),
        "maximum": max(values),
        "minimum": min(values),
    }
