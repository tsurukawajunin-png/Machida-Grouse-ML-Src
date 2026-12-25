import tkinter as tk
from tkinter import messagebox
import base64


def decode_base64():
    try:
        encoded_text = input_text.get("1.0", tk.END).strip()

        if not encoded_text:
            messagebox.showwarning("警告", "Base64文字列を入力してください。")
            return

        decoded_bytes = base64.b64decode(encoded_text)
        decoded_text = decoded_bytes.decode("utf-8")

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, decoded_text)

    except Exception as e:
        messagebox.showerror("エラー", f"デコードに失敗しました。\n\n{e}")


def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


# ウィンドウ作成
root = tk.Tk()
root.title("Base64デコードツール")
root.geometry("700x500")

# 入力欄
tk.Label(root, text="Base64文字列").pack(anchor="w", padx=10, pady=(10, 0))

input_text = tk.Text(root, height=10)
input_text.pack(fill="both", expand=True, padx=10, pady=5)

# ボタン
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(
    button_frame,
    text="デコード",
    command=decode_base64,
    width=15
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="クリア",
    command=clear_text,
    width=15
).pack(side=tk.LEFT, padx=5)

# 出力欄
tk.Label(root, text="デコード結果").pack(anchor="w", padx=10)

output_text = tk.Text(root, height=10)
output_text.pack(fill="both", expand=True, padx=10, pady=5)

root.mainloop()