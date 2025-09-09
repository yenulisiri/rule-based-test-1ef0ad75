import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator, CalculatorUI  # Import actual classes from rule-based code

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
    
    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide_functionality(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)
    
    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10, -2)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)
    
    def test_divide_zero_by_number(self):
        result = self.calculator.divide(0, 5)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)
        
class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition_then_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['5', '5', '5', '6'])
    @patch('builtins.print')
    def test_start_clear_then_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")
    
    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_input_then_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_keyboard_interrupt(self, mock_print, mock_input):
        with patch('builtins.input', side_effect=KeyboardInterrupt):
            self.ui.start()
        mock_print.assert_called_with("\nGoodbye!")

    @patch('builtins.input', side_effect=['1', 'a', '3', '6'])
    @patch('builtins.print')
    def test_start_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_show_menu(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(mock_print.call_count > 0)

    @patch('builtins.input', side_effect=['5'])
    def test_get_number_input_valid(self, mock_input):
        self.assertEqual(self.ui.getNumberInput("Enter number: "), 5.0)

    @patch('builtins.input', side_effect=['abc', '5'])
    @patch('builtins.print')
    def test_get_number_input_invalid_then_valid(self, mock_print, mock_input):
        self.assertEqual(self.ui.getNumberInput("Enter number: "), 5.0)
        mock_print.assert_called_with("Please enter a valid number!")

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_perform_calculation_addition(self, mock_print, mock_input):
        self.ui.performCalculation('1')
        mock_print.assert_called_with('5.0 + 3.0 = 8.0')

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_perform_calculation_subtraction(self, mock_print, mock_input):
        self.ui.performCalculation('2')
        mock_print.assert_called_with('5.0 - 3.0 = 2.0')

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_perform_calculation_multiplication(self, mock_print, mock_input):
        self.ui.performCalculation('3')
        mock_print.assert_called_with('5.0 * 3.0 = 15.0')

    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_perform_calculation_division(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        mock_print.assert_called_with('5.0 / 3.0 = 1.6666666666666667')

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('builtins.print')
    def test_perform_calculation_division_by_zero(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        mock_print.assert_called_with('Error: Cannot divide by zero')

if __name__ == '__main__':
    unittest.main()