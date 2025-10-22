import tkinter as tk

expenses = []

def add_expense():
    amount = entry_amount.get()
    category = entry_category.get()
    note = entry_note.get()
    if amount.strip() == "" or category.strip() == "":
        label_status.config(text="لطفا مبلغ و دسته را پر کن!", fg="red")
        return
    try:
        amount = float(amount)
    except:
        label_status.config(text="مبلغ باید عدد باشد!", fg="red")
        return

    expenses.append((amount, category, note))
    update_list()
    entry_amount.delete(0, tk.END)
    entry_category.delete(0, tk.END)
    entry_note.delete(0, tk.END)
    label_status.config(text="افزوده شد ✓", fg="green")

def update_list():
    listbox.delete(0, tk.END)
    total = 0
    for ex in expenses:
        total += ex[0]
        text = f"{ex[1]} - {ex[0]} تومان"
        if ex[2]:
            text += f" ({ex[2]})"
        listbox.insert(tk.END, text)
    label_total.config(text=f"جمع کل: {total} تومان")

def clear_all():
    expenses.clear()
    listbox.delete(0, tk.END)
    label_total.config(text="جمع کل: 0 تومان")
    label_status.config(text="همه چیز پاک شد", fg="gray")

root = tk.Tk()
root.title("مدیریت هزینه روزانه ")
root.geometry("400x400")

tk.Label(root, text="مبلغ:").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

tk.Label(root, text="دسته:").pack()
entry_category = tk.Entry(root)
entry_category.pack()

tk.Label(root, text="توضیح (اختیاری):").pack()
entry_note = tk.Entry(root)
entry_note.pack()

tk.Button(root, text="افزودن هزینه", command=add_expense).pack(pady=5)
tk.Button(root, text="پاک کردن همه", command=clear_all).pack()

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=5)

label_total = tk.Label(root, text="جمع کل: 0 تومان", font=("Arial", 10, "bold"))
label_total.pack()

label_status = tk.Label(root, text="")
label_status.pack()

root.mainloop()
