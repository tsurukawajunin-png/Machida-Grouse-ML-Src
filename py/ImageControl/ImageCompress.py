import os
import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import Image


class ImageCompressApp:
    def __init__(self, root):
        self.root = root
        self.root.title("画像圧縮")
        self.root.resizable(False, False)

        self.input_path = tk.StringVar()

        tk.Label(root, text="画像ファイル").grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
        tk.Entry(root, textvariable=self.input_path, width=50, state="readonly").grid(
            row=1, column=0, padx=(10, 5), pady=5, sticky="ew"
        )
        tk.Button(root, text="選択", command=self.select_image).grid(row=1, column=1, padx=(5, 10), pady=5)

        tk.Label(root, text="圧縮率（画質）").grid(row=2, column=0, padx=10, pady=(10, 5), sticky="w")

        frame = tk.Frame(root)
        frame.grid(row=3, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
        self.quality = tk.IntVar(value=80)
        tk.Scale(
            frame,
            from_=1,
            to=100,
            orient="horizontal",
            variable=self.quality,
            length=380,
        ).pack(side="left", fill="x", expand=True)
        tk.Label(frame, textvariable=self.quality, width=4).pack(side="right")

        tk.Button(root, text="圧縮して保存", command=self.compress_image, width=20).grid(
            row=4, column=0, columnspan=2, padx=10, pady=(15, 10)
        )

    def select_image(self):
        path = filedialog.askopenfilename(
            title="画像を選択",
            filetypes=[
                ("画像ファイル", "*.jpg *.jpeg *.png *.bmp *.webp *.gif *.tiff"),
                ("すべてのファイル", "*.*"),
            ],
        )
        if path:
            self.input_path.set(path)

    def compress_image(self):
        source = self.input_path.get()
        if not source:
            messagebox.showwarning("確認", "圧縮する画像を選択してください。")
            return

        extension = os.path.splitext(source)[1].lower()
        if extension not in (".jpg", ".jpeg", ".png", ".bmp", ".webp", ".gif", ".tiff"):
            messagebox.showerror("エラー", "対応していない画像形式です。")
            return

        save_path = filedialog.asksaveasfilename(
            title="圧縮画像を保存",
            defaultextension=extension,
            initialfile=os.path.splitext(os.path.basename(source))[0] + "_compressed" + extension,
            filetypes=[("画像ファイル", "*" + extension), ("すべてのファイル", "*.*")],
        )
        if not save_path:
            return

        try:
            quality = max(1, min(100, self.quality.get()))
            with Image.open(source) as image:
                image.load()

                if extension == ".png":
                    image.save(save_path, format="PNG", optimize=True, compress_level=max(0, 9 - quality // 10))
                elif extension == ".webp":
                    image.save(save_path, format="WEBP", quality=quality)
                elif extension in (".jpg", ".jpeg"):
                    if image.mode in ("RGBA", "LA", "P"):
                        background = Image.new("RGB", image.size, (255, 255, 255))
                        if "A" in image.mode:
                            background.paste(image, mask=image.getchannel("A"))
                        else:
                            background.paste(image)
                        image = background
                    else:
                        image = image.convert("RGB")
                    image.save(save_path, format="JPEG", quality=quality, optimize=True)
                elif extension == ".gif":
                    image.save(save_path, format="GIF", optimize=True)
                else:
                    image.save(save_path, optimize=True, quality=quality)

            messagebox.showinfo("完了", "画像を圧縮して保存しました。")
        except Exception as error:
            messagebox.showerror("エラー", "画像の圧縮に失敗しました。\n" + str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageCompressApp(root)
    root.mainloop()
