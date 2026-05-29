#Currency exchanger
#listing current values

USD_TO_EUR = 0.92
USD_TO_PKR = 278.50
USD_TO_GBP = 0.78

#making function

def currency_converter(usd_amount, exchange_rate, currency_name):
    converted_total = usd_amount * exchange_rate
    print(f"\n {usd_amount} USD is equal to {converted_total:.2f} {currency_name}")

#introductiom

print('--- Welcome to the Currency Converter ---')

#getting input

usd_amount = float(input('Enter the amount in USD you want to convert: '))

#conversion of currency

print("\nChoose the currency you want to convert to:")
print("1. EUR (Euros)")
print("2. PKR (Pakistani Rupees)")
print("3. GBP (British Pounds)")

choice = input('Enter the number of your choice(1,2,3):  ')

if choice == '1':
    rate = USD_TO_EUR
    name = 'EUR'
    currency_converter(usd_amount, rate, name)
elif choice == '2':
    rate = USD_TO_PKR
    name = 'PKR'
    currency_converter(usd_amount, rate, name)
elif choice == '3':
    rate = USD_TO_GBP
    name = 'GBP'
    currency_converter(usd_amount, rate, name)
else:
    print('Invalid choice!')