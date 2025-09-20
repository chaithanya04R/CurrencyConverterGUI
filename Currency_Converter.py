# currency_converter_gui.py

import tkinter as tk
from tkinter import ttk, messagebox
import requests
import datetime as dt

# Currency converter class
class CurrencyConverter:
    def __init__(self, url='https://api.exchangerate.host/latest'):
        self.url = url
        # Default fallback rates (common currencies)
        self.rates = {
            "USD": 1.0,
            "EUR": 0.92,
            "INR": 83.0,
            "IDR": 15000.0,
            "GBP": 0.81,
            "JPY": 142.0,
            "AUD": 1.58
        }
        try:
            self.response = requests.get(self.url, timeout=5)
            self.response.raise_for_status()
            data = self.response.json()
            if data.get('rates'):
                self.rates = data['rates']
        except Exception as e:
            messagebox.showwarning("Warning", f"Could not fetch live rates.\nUsing fallback rates.\n{e}")

    def convert(self, amount, base_currency, des_currency):
        if base_currency not in self.rates or des_currency not in self.rates:
            messagebox.showerror("Error", f"Currency not available: {base_currency} or {des_currency}")
            return "N/A"
        if base_currency != 'EUR':
            amount = amount / self.rates[base_currency]
        amount = round(amount * self.rates[des_currency], 2)
        return '{:,}'.format(amount)


# Main GUI window
class Main(tk.Tk):
    def __init__(self, converter):
        super().__init__()
        self.title('Currency Converter')
        self.geometry('400x400')
        self.config(bg='#3A3B3C')
        self.converter = converter

        # Title
        tk.Label(self, text='Currency Converter', bg='#3A3B3C', fg='white',
                 font=('franklin gothic medium', 20), relief='sunken'
                 ).place(x=200, y=35, anchor='center')

        # Date
        tk.Label(self, text=f'{dt.datetime.now():%A, %B %d, %Y}',
                 bg='#3A3B3C', fg='white', font=('calibri', 10)
                 ).place(x=0, y=400, anchor='sw')

        # Version
        tk.Label(self, text='v1.0', bg='#3A3B3C', fg='white', font=('calibri', 10)
                 ).place(x=400, y=400, anchor='se')

        # Amount
        tk.Label(self, text='Input Amount:', bg='#3A3B3C', fg='white',
                 font=('franklin gothic book', 15)
                 ).place(x=200, y=80, anchor='center')

        self.amount_entry = tk.Entry(self, width=25)
        self.amount_entry.place(x=200, y=110, anchor='center')

        # From/To labels
        tk.Label(self, text='From:', bg='#3A3B3C', fg='white', font=('franklin gothic book', 15)
                 ).place(x=200, y=140, anchor='center')
        tk.Label(self, text='To:', bg='#3A3B3C', fg='white', font=('franklin gothic book', 15)
                 ).place(x=200, y=200, anchor='center')

        # Dropdowns
        self.currency_variable1 = tk.StringVar(self)
        self.currency_variable2 = tk.StringVar(self)
        currencies = list(self.converter.rates.keys())
        self.currency_variable1.set(currencies[0])
        self.currency_variable2.set(currencies[0])

        ttk.Combobox(self, width=20, textvariable=self.currency_variable1,
                     values=currencies, state='readonly'
                     ).place(x=200, y=170, anchor='center')

        ttk.Combobox(self, width=20, textvariable=self.currency_variable2,
                     values=currencies, state='readonly'
                     ).place(x=200, y=230, anchor='center')

        # Buttons
        tk.Button(self, text='Convert', bg='#52595D', fg='white',
                  command=self.processed
                  ).place(x=170, y=270, anchor='center')

        tk.Button(self, text='Clear', bg='red', fg='white',
                  command=self.clear
                  ).place(x=230, y=270, anchor='center')

        # Result
        self.final_result = tk.Label(self, text='', bg='#52595D', fg='white',
                                     font=('calibri', 12), relief='sunken', width=40)
        self.final_result.place(x=200, y=310, anchor='center')

    def clear(self):
        self.amount_entry.delete(0, tk.END)
        self.final_result.config(text='')

    def processed(self):
        try:
            amount = float(self.amount_entry.get())
            base = self.currency_variable1.get()
            dest = self.currency_variable2.get()
            converted_amount = self.converter.convert(amount, base, dest)
            if converted_amount != "N/A":
                amount_str = '{:,}'.format(amount)
                self.final_result.config(text=f'{amount_str} {base} = {converted_amount} {dest}')
        except ValueError:
            messagebox.showwarning("Warning", "Please enter a valid numeric amount!")


if __name__ == '__main__':
    converter = CurrencyConverter()
    app = Main(converter)
    app.mainloop()
