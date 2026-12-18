def run_mobile_app():
    from kivy.app import App
    from kivy.metrics import dp, sp
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.gridlayout import GridLayout
    from kivy.uix.label import Label
    from kivy.uix.screenmanager import Screen, ScreenManager
    from kivy.uix.scrollview import ScrollView
    from kivy.uix.textinput import TextInput
    from kivy.core.window import Window

    from app_logic import analyze_matrix, calculate_total, format_rupiah

    ink = (0.10, 0.16, 0.22, 1)
    accent = (0.08, 0.43, 0.40, 1)
    muted = (0.34, 0.40, 0.45, 1)

    def label(text, height=None, color=ink, font_size=16, bold=False):
        widget = Label(
            text=text,
            color=color,
            font_size=sp(font_size),
            bold=bold,
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=dp(height or 34),
        )
        widget.bind(size=lambda instance, size: setattr(instance, "text_size", (size[0], None)))
        return widget

    def button(text, callback):
        widget = Button(
            text=text,
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=accent,
            color=(1, 1, 1, 1),
            font_size=sp(16),
        )
        widget.bind(on_release=callback)
        return widget

    def text_input(hint, input_filter=None):
        return TextInput(
            hint_text=hint,
            multiline=False,
            input_filter=input_filter,
            input_type="number" if input_filter in ("int", "float") else "text",
            size_hint_y=None,
            height=dp(48),
            padding=(dp(12), dp(12)),
            font_size=sp(16),
        )

    class UASAlgoritmaApp(App):
        title = "UAS Algoritma"

        def build(self):
            Window.clearcolor = (0.96, 0.97, 0.98, 1)
            self.screens = ScreenManager()
            self.screens.add_widget(self.create_home_screen())
            self.screens.add_widget(self.create_matrix_screen())
            self.screens.add_widget(self.create_cashier_screen())
            return self.screens

        def make_page(self, name, title):
            screen = Screen(name=name)
            scroll = ScrollView()
            content = BoxLayout(
                orientation="vertical",
                padding=(dp(20), dp(20)),
                spacing=dp(12),
                size_hint_y=None,
            )
            content.bind(minimum_height=content.setter("height"))
            scroll.add_widget(content)
            screen.add_widget(scroll)
            content.add_widget(label(title, height=44, font_size=23, bold=True))
            return screen, content

        def create_home_screen(self):
            screen, content = self.make_page("home", "UAS Algoritma")
            content.add_widget(
                label(
                    "Pilih fitur yang ingin digunakan.",
                    height=48,
                    color=muted,
                )
            )
            content.add_widget(button("Analisis Matriks", lambda *_: self.show_screen("matrix")))
            content.add_widget(button("Sistem Kasir", lambda *_: self.show_screen("cashier")))
            content.add_widget(
                label(
                    "Analisis matriks 1-5 baris/kolom dan pengelolaan belanja sederhana.",
                    height=70,
                    color=muted,
                )
            )
            return screen

        def create_matrix_screen(self):
            screen, content = self.make_page("matrix", "Analisis Matriks")
            content.add_widget(button("<  Menu Utama", lambda *_: self.show_screen("home")))
            content.add_widget(label("Ukuran matriks (1 sampai 5)", height=28, bold=True))

            dimensions = BoxLayout(
                orientation="horizontal",
                size_hint_y=None,
                height=dp(48),
                spacing=dp(10),
            )
            self.matrix_rows = text_input("Baris", "int")
            self.matrix_columns = text_input("Kolom", "int")
            dimensions.add_widget(self.matrix_rows)
            dimensions.add_widget(self.matrix_columns)
            content.add_widget(dimensions)
            content.add_widget(button("Buat / Perbarui Matriks", self.configure_matrix))
            self.matrix_grid = GridLayout(
                cols=2,
                spacing=dp(8),
                size_hint_y=None,
                row_default_height=dp(48),
                row_force_default=True,
            )
            self.matrix_grid.bind(minimum_height=self.matrix_grid.setter("height"))
            content.add_widget(self.matrix_grid)
            content.add_widget(button("Hitung Hasil", self.calculate_matrix))
            self.matrix_result = label("Hasil analisis akan tampil di sini.", height=120, color=muted)
            content.add_widget(self.matrix_result)
            self.matrix_rows.text = "2"
            self.matrix_columns.text = "2"
            self.configure_matrix()
            return screen

        def configure_matrix(self, *_):
            try:
                rows = int(self.matrix_rows.text)
                columns = int(self.matrix_columns.text)
                if not 1 <= rows <= 5 or not 1 <= columns <= 5:
                    raise ValueError("Jumlah baris dan kolom harus antara 1 sampai 5.")
            except ValueError as error:
                self.matrix_result.text = str(error) or "Masukkan jumlah baris dan kolom yang valid."
                return

            self.matrix_grid.clear_widgets()
            self.matrix_grid.cols = columns
            self.matrix_inputs = []
            for row in range(rows):
                for column in range(columns):
                    field = text_input(f"[{row + 1}, {column + 1}]", "float")
                    self.matrix_grid.add_widget(field)
                    self.matrix_inputs.append(field)
            self.matrix_result.text = "Masukkan angka pada setiap sel, lalu tekan Hitung Hasil."

        def calculate_matrix(self, *_):
            try:
                rows = int(self.matrix_rows.text)
                columns = int(self.matrix_columns.text)
                if len(self.matrix_inputs) != rows * columns:
                    raise ValueError("Buat matriks terlebih dahulu sesuai ukuran yang dipilih.")
                values = []
                for field in self.matrix_inputs:
                    value = float(field.text)
                    values.append(value)
                matrix = [
                    values[start : start + columns]
                    for start in range(0, len(values), columns)
                ]
                result = analyze_matrix(matrix)
                matrix_text = "\n".join(
                    " | ".join(f"{value:g}" for value in row) for row in matrix
                )
                self.matrix_result.text = (
                    f"Matriks:\n{matrix_text}\n\n"
                    f"Total: {result['total']:g}\n"
                    f"Rata-rata: {result['average']:.2f}\n"
                    f"Maksimum: {result['maximum']:g}\n"
                    f"Minimum: {result['minimum']:g}"
                )
                self.matrix_result.height = dp(max(160, 24 * (rows + 6)))
            except (ValueError, ZeroDivisionError) as error:
                self.matrix_result.text = f"Periksa input: {error}"

        def create_cashier_screen(self):
            screen, content = self.make_page("cashier", "Sistem Kasir")
            content.add_widget(button("<  Menu Utama", lambda *_: self.show_screen("home")))
            content.add_widget(label("Tambah item", height=28, bold=True))
            self.item_name = text_input("Nama item")
            self.item_price = text_input("Harga satuan (Rp)", "float")
            self.item_quantity = text_input("Jumlah", "int")
            content.add_widget(self.item_name)
            content.add_widget(self.item_price)
            content.add_widget(self.item_quantity)
            content.add_widget(button("Tambah ke Keranjang", self.add_item))
            content.add_widget(label("Daftar belanja", height=32, bold=True))
            self.cart_label = label("Daftar belanja masih kosong.", height=100, color=muted)
            content.add_widget(self.cart_label)
            content.add_widget(label("Pembayaran", height=32, bold=True))
            self.payment = text_input("Jumlah pembayaran (Rp)", "float")
            content.add_widget(self.payment)
            content.add_widget(button("Proses Pembayaran", self.checkout))
            self.cashier_result = label("", height=100, color=muted)
            content.add_widget(self.cashier_result)
            self.shopping_items = []
            return screen

        def add_item(self, *_):
            name = self.item_name.text.strip()
            try:
                price = float(self.item_price.text)
                quantity = int(self.item_quantity.text)
                if not name:
                    raise ValueError("Nama item tidak boleh kosong.")
                if price < 0:
                    raise ValueError("Harga tidak boleh kurang dari nol.")
                if quantity < 1:
                    raise ValueError("Jumlah harus minimal 1.")
            except ValueError as error:
                self.cashier_result.text = f"Periksa input: {error}"
                return

            self.shopping_items.append(
                {"name": name, "price": price, "quantity": quantity}
            )
            self.item_name.text = ""
            self.item_price.text = ""
            self.item_quantity.text = ""
            self.cashier_result.text = "Item berhasil ditambahkan."
            self.update_cart()

        def update_cart(self):
            if not self.shopping_items:
                self.cart_label.text = "Daftar belanja masih kosong."
                return
            lines = [
                f"{index}. {item['name']} - {item['quantity']} x "
                f"{format_rupiah(item['price'])} = "
                f"{format_rupiah(item['price'] * item['quantity'])}"
                for index, item in enumerate(self.shopping_items, start=1)
            ]
            lines.append(f"\nTotal: {format_rupiah(calculate_total(self.shopping_items))}")
            self.cart_label.text = "\n".join(lines)
            self.cart_label.height = dp(max(80, 30 * len(lines)))

        def checkout(self, *_):
            if not self.shopping_items:
                self.cashier_result.text = "Keranjang masih kosong."
                return
            try:
                payment = float(self.payment.text)
                if payment < 0:
                    raise ValueError("Pembayaran tidak boleh kurang dari nol.")
            except ValueError as error:
                self.cashier_result.text = f"Periksa input: {error}"
                return

            total = calculate_total(self.shopping_items)
            if payment < total:
                self.cashier_result.text = (
                    f"Pembayaran kurang {format_rupiah(total - payment)}."
                )
                return

            change = payment - total
            receipt = [
                f"{index}. {item['name']} - {item['quantity']} x "
                f"{format_rupiah(item['price'])} = "
                f"{format_rupiah(item['price'] * item['quantity'])}"
                for index, item in enumerate(self.shopping_items, start=1)
            ]
            self.shopping_items.clear()
            self.payment.text = ""
            self.update_cart()
            receipt.extend(
                [
                    f"Total: {format_rupiah(total)}",
                    f"Dibayar: {format_rupiah(payment)}",
                    f"Kembalian: {format_rupiah(change)}",
                    "Pembayaran berhasil. Terima kasih!",
                ]
            )
            self.cashier_result.text = "\n".join(receipt)
            self.cashier_result.height = dp(max(100, 26 * len(receipt)))

        def show_screen(self, name):
            self.screens.current = name

    UASAlgoritmaApp().run()
