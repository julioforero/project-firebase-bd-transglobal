# ui.py
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from crud_service import CrudService

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CRUD Firebase + CSV")
        self.geometry("800x500")
        self.svc = CrudService()

        barra = tk.Frame(self)
        barra.pack(fill="x", padx=8, pady=6)

        tk.Button(barra, text="Importar CSV", command=self.on_importar).pack(side="left")
        tk.Button(barra, text="Listar", command=self.on_listar).pack(side="left", padx=6)
        tk.Button(barra, text="Crear", command=self.on_crear).pack(side="left")
        tk.Button(barra, text="Editar", command=self.on_editar).pack(side="left", padx=6)
        tk.Button(barra, text="Eliminar", command=self.on_eliminar).pack(side="left")

        self.tabla = ttk.Treeview(self, columns=("doc_id","nombre","email"), show="headings")
        for c in ("doc_id","nombre","email"):
            self.tabla.heading(c, text=c)
            self.tabla.column(c, width=220 if c!="doc_id" else 300)
        self.tabla.pack(fill="both", expand=True, padx=8, pady=6)

    def on_importar(self):
        path = filedialog.askopenfilename(filetypes=[("CSV","*.csv")])
        if not path: return
        n = self.svc.importar_csv(path)
        messagebox.showinfo("Importación", f"Filas importadas: {n}")
        self.on_listar()

    def on_listar(self):
        for r in self.tabla.get_children():
            self.tabla.delete(r)
        for d in self.svc.leer_todos():
            self.tabla.insert("", "end", values=(d.get("doc_id"), d.get("nombre",""), d.get("email","")))

    def on_crear(self):
        nombre = simpledialog.askstring("Crear", "nombre:")
        email  = simpledialog.askstring("Crear", "email:")
        if not nombre or not email: return
        self.svc.crear({"nombre": nombre, "email": email})
        self.on_listar()

    def on_editar(self):
        sel = self.tabla.selection()
        if not sel: return
        doc_id, nombre, email = self.tabla.item(sel[0])["values"]
        nombre2 = simpledialog.askstring("Editar", "nombre:", initialvalue=nombre) or nombre
        email2  = simpledialog.askstring("Editar", "email:",  initialvalue=email)  or email
        self.svc.actualizar(doc_id, {"nombre": nombre2, "email": email2})
        self.on_listar()

    def on_eliminar(self):
        sel = self.tabla.selection()
        if not sel: return
        doc_id = self.tabla.item(sel[0])["values"][0]
        if messagebox.askyesno("Eliminar", "¿Seguro?"):
            self.svc.eliminar(doc_id)
            self.on_listar()

def run_app():
    app = App()
    app.mainloop()
