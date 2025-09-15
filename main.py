# Working with Numbers
from pyscript import display, document
    
def formula(e):
    document.getElementById('output').innerHTML = ""
    first_addend = float(document.getElementById('number1').value)
    second_addend = float(document.getElementById('number2').value)
    third_integer = float(document.getElementById('number3').value)
    final_sum = (first_addend + second_addend) / 2 * third_integer
    
    display(f'The formula of this trapezoid is {final_sum}.', target="output")