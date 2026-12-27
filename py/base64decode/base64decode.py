import tkinter as tk
from tkinter import messagebox
import base64
import re


_HEADER_FIELD = re.compile(r"^[A-Za-z0-9-]+:")
_BASE64_LINE = re.compile(r"^[A-Za-z0-9+/]+={0,2}$")
_QUOTE_START = re.compile(
    r"^\s*(?:-{2,}\s*Original Message\s*-{2,}|On .+wrote:|.+さんは書きました[:：]?)\s*$",
    re.IGNORECASE,
)


def _email_body_lines(text):
    lines = text.splitlines()
    header_end = 0

    for index, line in enumerate(lines):
        if _HEADER_FIELD.match(line):
            header_end = index + 1
        elif line.startswith((" ", "\t")) and header_end:
            continue
        elif not line.strip() and header_end:
            return lines[index + 1:]
        else:
            break
    return lines


def _decode_base64_blocks(text):
    decoded_blocks = []
    current_block = []

    def decode_block():
        if not current_block:
            return

        encoded = "".join(current_block)
        current_block.clear()
        if len(encoded) < 4 or len(encoded) % 4 == 1:
            return

        encoded += "=" * (-len(encoded) % 4)
        try:
            decoded = base64.b64decode(encoded, validate=True).decode("utf-8")
        except ValueError:
            return
        decoded_blocks.append(decoded)

    for line in _email_body_lines(text):
        if _QUOTE_START.match(line):
            break
        if line.lstrip().startswith(">"):
            decode_block()
            continue

        candidate = line.strip()
        if _BASE64_LINE.fullmatch(candidate):
            current_block.append(candidate)
        else:
            decode_block()

    decode_block()
    return "\n".join(decoded_blocks)


def decode_base64():
    try:
        email_text = input_text.get("1.0", tk.END).strip()

        if not email_text:
            messagebox.showwarning("警告", "メール本文またはBase64文字列を入力してください。")
            return

        decoded_text = _decode_base64_blocks(email_text)
        if not decoded_text:
            messagebox.showwarning("警告", "本文にデコード可能なBase64部分が見つかりませんでした。")
            return

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, decoded_text)

    except (UnicodeDecodeError, ValueError) as e:
        messagebox.showerror("エラー", f"デコードに失敗しました。\n\n{e}")


def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


# ウィンドウ作成
root = tk.Tk()
root.title("Base64デコードツール")
root.geometry("700x500")

# 入力欄
tk.Label(root, text="メール本文またはメール全文").pack(anchor="w", padx=10, pady=(10, 0))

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