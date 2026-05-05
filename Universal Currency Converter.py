'''
Universal Currency Converter - Convert ANY currency to ANY currency
Supports all major world currencies with real-time exchange rates.
Uses exchangerate-api.com for accurate, up-to-date rates.
'''

import requests
import sys

def get_available_currencies():
    """Get list of all available currencies from the API"""
    try:
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return list(data['rates'].keys()) + ['USD']
        else:
            return None
    except:
        return None

def convert_currency(amount, base_currency, target_currency):
    """Convert amount from base currency to target currency"""
    exchange_rate = get_exchange_rate(base_currency, target_currency)
    if exchange_rate is not None:
        converted_amount = round(amount * exchange_rate, 6)
        return converted_amount
    else:
        return None

def get_exchange_rate(base_currency, target_currency):
    """Get real-time exchange rate between two currencies"""
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency.upper()}"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            rates = data["rates"]
            
            if target_currency.upper() in rates:
                return rates[target_currency.upper()]
            else:
                print(f"Error: Target currency '{target_currency}' not found")
                return None
        else:
            print(f"Error: API request failed with status code {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Error: Network request failed - {e}")
        return None
    except KeyError as e:
        print(f"Error: Invalid currency code - {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def validate_currency_code(currency_code, available_currencies):
    """Validate if currency code exists in available currencies"""
    return currency_code.upper() in available_currencies

def display_popular_currencies():
    """Display commonly used currencies for reference"""
    popular = {
        'USD': 'US Dollar',
        'EUR': 'Euro',
        'GBP': 'British Pound',
        'JPY': 'Japanese Yen',
        'INR': 'Indian Rupee',
        'CNY': 'Chinese Yuan',
        'AUD': 'Australian Dollar',
        'CAD': 'Canadian Dollar',
        'CHF': 'Swiss Franc',
        'NPR': 'Nepalese Rupee',
        'SAR': 'Saudi Riyal',
        'AED': 'UAE Dirham',
        'THB': 'Thai Baht',
        'SGD': 'Singapore Dollar',
        'HKD': 'Hong Kong Dollar'
    }
    
    print("\n🌍 Popular Currency Codes:")
    print("-" * 40)
    for code, name in popular.items():
        print(f"  {code:4} - {name}")
    print("-" * 40)

def main():
    print("🌐 Universal Currency Converter")
    print("Convert ANY currency to ANY currency")
    print("=" * 50)
    
    # Get available currencies
    print("📡 Fetching available currencies...")
    available_currencies = get_available_currencies()
    
    if not available_currencies:
        print("❌ Failed to fetch currency list. Please check your internet connection.")
        return
    
    print(f"✅ {len(available_currencies)} currencies available")
    
    # Show popular currencies for reference
    display_popular_currencies()
    
    while True:
        try:
            # Get base currency
            while True:
                base_currency = input(f"\n💱 Enter base currency code (or 'list' to see all, 'quit' to exit): ").strip().upper()
                
                if base_currency == 'QUIT':
                    print("👋 Goodbye!")
                    return
                elif base_currency == 'LIST':
                    print("\n📋 All Available Currencies:")
                    print("-" * 60)
                    for i, currency in enumerate(sorted(available_currencies), 1):
                        print(f"{currency:4}", end='  ')
                        if i % 10 == 0:
                            print()
                    print("\n" + "-" * 60)
                    continue
                elif validate_currency_code(base_currency, available_currencies):
                    break
                else:
                    print(f"❌ '{base_currency}' is not a valid currency code. Please try again.")
            
            # Get amount
            while True:
                try:
                    amount = float(input(f"💰 Enter amount in {base_currency}: "))
                    if amount <= 0:
                        print("❌ Amount must be positive. Please try again.")
                        continue
                    break
                except ValueError:
                    print("❌ Invalid amount. Please enter a valid number.")
            
            # Get target currency
            while True:
                target_currency = input(f"🎯 Enter target currency code: ").strip().upper()
                
                if target_currency == 'QUIT':
                    print("👋 Goodbye!")
                    return
                elif target_currency == base_currency:
                    print("⚠️  Target currency cannot be the same as base currency.")
                    continue
                elif validate_currency_code(target_currency, available_currencies):
                    break
                else:
                    print(f"❌ '{target_currency}' is not a valid currency code. Please try again.")
            
            # Perform conversion
            print(f"\n🔄 Converting {amount} {base_currency} to {target_currency}...")
            converted_amount = convert_currency(amount, base_currency, target_currency)
            
            if converted_amount is not None:
                print(f"\n✅ Conversion Result:")
                print(f"💵 {amount:,.2f} {base_currency} = {converted_amount:,.6f} {target_currency}")
                
                # Show exchange rate
                exchange_rate = get_exchange_rate(base_currency, target_currency)
                if exchange_rate:
                    print(f"📊 Exchange Rate: 1 {base_currency} = {exchange_rate:.6f} {target_currency}")
            else:
                print("❌ Conversion failed. Please try again.")
            
            # Ask if user wants to continue
            while True:
                choice = input("\n❓ Do you want to perform another conversion? (yes/no): ").strip().lower()
                if choice in ['yes', 'y', 'no', 'n']:
                    break
                else:
                    print("Please enter 'yes' or 'no'.")
            
            if choice in ['no', 'n']:
                print("👋 Thank you for using Universal Currency Converter!")
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()
