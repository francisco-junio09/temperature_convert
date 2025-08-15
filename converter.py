def temperature_converter(celsius, output_format='f'):
    if output_format == 'f':
        fahrenheit = (celsius * 9/5) + 32
        return fahrenheit
    elif output_format == 'k':
        kelvin = celsius + 273
        return kelvin
    else:
        print('choose something valid F or K')

temp_celsius = 25
temp_fahrenheit = temperature_converter(temp_celsius)
print(f'{temp_celsius}c é giual a {temp_fahrenheit}')
temp_kelvin = temperature_converter(temp_celsius, 'k')
print(f'{temp_celsius}c é igual a {temp_kelvin}k')