from tkinter import Tk, Label, Entry, Button

FONT = ("Arial", 11, "bold")

window = Tk()
window.title("Mile to KM Converter")
window.minsize(width=300, height=100)
window.config(padx=10, pady=20)

mile_input = Entry(width=13)
mile_input.grid(column=1, row=0)

mile_label = Label(text="Miles", font=FONT)
mile_label.grid(column=2, row=0)

label = Label(text="is equal to ", font=FONT)
label.grid(column=0, row=1)

km_result_label = Label(text="0", font=FONT)
km_result_label.grid(column=1, row=1)

km_label = Label(text="Km", font=FONT)
km_label.grid(column=2, row=1)

def calculate():
    mile_in_km = float(mile_input.get() if mile_input.get() != '' else 0) * 1.609344
    km_result_label.config(text=str(round(mile_in_km)))

button = Button(text="Calculate", command=calculate, font=FONT)
button.grid(column=1, row=2)

window.mainloop()