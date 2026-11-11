import math
import requests

class NetworkFailureError(Exception): #Should trigger when the timeout for receiving a response from the api is exceeded.
      pass

class BadStatusError(Exception): #Should trigger when the server sends a negative status code.
    pass

class UnknownCurrencyCodeError(Exception): #Should trigger when the currency code, from_code or to_code could not be found on the api.
    pass

class InvalidAmountError(Exception): #Should trigger when the amount is less than zero or not numeric.
    pass

class UnexpectedReplyError(Exception): #Should trigger when the response from the api does not have an expected value.
    pass

def get_rates(timeout=15):
    try:
        response = requests.get(
            "https://api.frankfurter.dev/v2/rates",
            timeout=timeout
        )
        response.raise_for_status() #It does nothing for 2xx, and raises HTTPError for 4xx and 5xx
    except requests.exceptions.HTTPError as em:
           raise BadStatusError("The currency converter service returned an error") from em
    except requests.exceptions.RequestException as em:
           raise NetworkFailureError("Could not reach the CC API") from em

    try:
        data = response.json()
    except ValueError as em:
        raise UnexpectedReplyError("The reply was not valid JSON") from em

    try:
        rates = {entry["quote"] : entry["rate"] for entry in data}
    except (KeyError, TypeError) as em:
        raise UnexpectedReplyError("The reply was not in the expected format") from em

    return rates

def convert(amount, from_code, to_code, rates):
#Verify that the amount is valid.
    from_code = from_code.strip().upper()
    to_code = to_code.strip().upper()
    if isinstance(amount, bool):
        raise InvalidAmountError("Amount must be a number")
    elif not isinstance(amount, (float, int)):
        raise InvalidAmountError("Amount must be a number")
    elif not math.isfinite(amount):
        raise InvalidAmountError("Amount must be finite")
    elif amount <= 0:
        raise InvalidAmountError("Amount cannot be zero or less")

#Now, verify if both currency codes are in the dictionary keys.
    if from_code not in rates.keys():
        raise UnknownCurrencyCodeError(f"Unknown Currency code {from_code}")
    elif to_code not in rates.keys():
        raise UnknownCurrencyCodeError(f"Unknown Currency code {to_code}")
    try:
       result = amount / rates[from_code] * rates[to_code] #result is the amount of the currency(to_code) when compared to from_code. This formula uses EUR as a middle ground for conversion. Refer to the API for more info.
    except ZeroDivisionError as em:
        print(f"{em}")
    return result

if __name__ == "__main__":
        try:
            rates_ = get_rates()
            amount_ = float(input("Enter an amount: "))
            from_code_ = input("Enter first currency: ")
            to_code_ = input("Enter second currency: ")
            result_ = convert(amount_, from_code_, to_code_, rates_)
            print(f"{result_:.2f}")
        except ValueError as e:
            print(f"Wrong data type: {e}")
        except NetworkFailureError as e:
            print(f"{e}")
        except BadStatusError as e:
            print(f"{e}")
        except UnknownCurrencyCodeError as e:
            print(f"{e}")
        except InvalidAmountError as e:
            print(f"{e}")
        except UnexpectedReplyError as e:
            print(f"{e}")




