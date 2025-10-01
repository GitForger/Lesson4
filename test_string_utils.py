import pytest
from string_utils import StringUtils

class TestStringUtils:
    
    @pytest.fixture
    def utils(self):
        return StringUtils()

    # Тесты для capitalize
    def test_capitalize_positive(self, utils: StringUtils):
        """Позитивные тесты для capitalize"""
        assert utils.capitalize("skypro") == "Skypro"
        assert utils.capitalize("hello") == "Hello"
        assert utils.capitalize("word") == "Word"

    def test_capitalize_already_capitalized(self, utils: StringUtils):
        """Тест когда первая буква уже заглавная"""
        assert utils.capitalize("Skypro") == "Skypro"
        assert utils.capitalize("Hello") == "Hello"

    def test_capitalize_empty_string(self, utils: StringUtils):
        """Тест с пустой строкой"""
        assert utils.capitalize("") == ""

    def test_capitalize_single_character(self, utils: StringUtils):
        """Тест с одним символом"""
        assert utils.capitalize("a") == "A"
        assert utils.capitalize("A") == "A"

    # Тесты для trim
    def test_trim_positive(self, utils: StringUtils):
        """Позитивные тесты для trim"""
        assert utils.trim("   skypro") == "skypro"
        assert utils.trim("  hello") == "hello"
        assert utils.trim(" world") == "world"

    def test_trim_no_spaces(self, utils: StringUtils):
        """Тест когда пробелов нет"""
        assert utils.trim("skypro") == "skypro"
        assert utils.trim("hello world") == "hello world"

    def test_trim_only_spaces(self, utils: StringUtils):
        """Тест когда только пробелы"""
        assert utils.trim("   ") == ""
        assert utils.trim("  ") == ""

    def test_trim_empty_string(self, utils: StringUtils):
        """Тест с пустой строкой"""
        assert utils.trim("") == ""

    def test_trim_spaces_in_middle_and_end(self, utils: StringUtils):
        """Тест когда пробелы в середине и конце"""
        assert utils.trim("  hello world  ") == "hello world  "

    # Тесты для contains
    def test_contains_positive(self, utils: StringUtils):
        """Позитивные тесты для contains"""
        assert utils.contains("SkyPro", "S") == True
        assert utils.contains("SkyPro", "k") == True
        assert utils.contains("SkyPro", "o") == True
        assert utils.contains("Hello World", " ") == True

    def test_contains_negative(self, utils: StringUtils):
        """Негативные тесты для contains"""
        assert utils.contains("SkyPro", "U") == False
        assert utils.contains("SkyPro", "z") == False
        assert utils.contains("", "a") == False

    def test_contains_empty_string(self, utils: StringUtils):
        """Тесты с пустой строкой"""
        assert utils.contains("", "") == True
        assert utils.contains("hello", "") == True

    def test_contains_case_sensitive(self, utils: StringUtils):
        """Тест чувствительности к регистру"""
        assert utils.contains("SkyPro", "s") == False
        assert utils.contains("SkyPro", "S") == True

    # Тесты для delete_symbol
    def test_delete_symbol_positive(self, utils: StringUtils):
        """Позитивные тесты для delete_symbol"""
        assert utils.delete_symbol("SkyPro", "k") == "SyPro"
        assert utils.delete_symbol("SkyPro", "Pro") == "Sky"
        assert utils.delete_symbol("hello", "l") == "heo"

    def test_delete_symbol_multiple_occurrences(self, utils: StringUtils):
        """Тест удаления нескольких вхождений"""
        assert utils.delete_symbol("banana", "a") == "bnn"
        assert utils.delete_symbol("hello world", "l") == "heo word"

    def test_delete_symbol_not_found(self, utils: StringUtils):
        """Тест когда символ не найден"""
        assert utils.delete_symbol("SkyPro", "X") == "SkyPro"
        assert utils.delete_symbol("hello", "z") == "hello"

    def test_delete_symbol_empty_string(self, utils: StringUtils):
        """Тесты с пустой строкой"""
        assert utils.delete_symbol("", "a") == ""
        assert utils.delete_symbol("hello", "") == "hello"

    def test_delete_symbol_all_characters(self, utils: StringUtils):
        """Тест удаления всех символов"""
        assert utils.delete_symbol("aaa", "a") == ""
        assert utils.delete_symbol("ababab", "a") == "bbb"

    def test_delete_symbol_special_characters(self, utils: StringUtils):
        """Тест со специальными символами"""
        assert utils.delete_symbol("hello!world", "!") == "helloworld"

        assert utils.delete_symbol("test\nstring", "\n") == "teststring"
