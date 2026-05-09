"""
Tests pour LunaChiffre 🌙
Ensembles de tests complets pour les fonctions de chiffrement ROT13.
"""

import pytest
from src.chiffre import encode, decode, cli


class TestEncode:
    """Tests pour la fonction encode."""

    def test_simple_text(self):
        """Teste l'encodage d'un texte simple."""
        assert encode("abc") == "nop"

    def test_simple_text_uppercase(self):
        """Teste l'encodage avec des majuscules."""
        assert encode("ABC") == "NOP"

    def test_mixed_case(self):
        """Teste l'encodage avec mélange de majuscules et minuscules."""
        assert encode("HelloWorld") == "UryybJbeyq"

    def test_numbers_unchanged(self):
        """Les chiffres ne doivent pas être modifiés."""
        assert encode("12345") == "12345"

    def test_spaces_unchanged(self):
        """Les espaces doivent rester intacts."""
        assert encode("hello world") == "uryyb jubyr"

    def test_special_chars_unchanged(self):
        """Les caractères spéciaux restent inchangés."""
        assert encode("hello!") == "uryyb!"

    def test_empty_string(self):
        """Teste l'encodage d'une chaîne vide."""
        assert encode("") == ""

    def test_rot13_self_inverse(self):
        """Teste que ROT13 est son propre inverse."""
        original = "Bonjour Luna! 🌙"
        assert decode(encode(original)) == original

    def test_full_alphabet_lowercase(self):
        """Teste l'encodage de tout l'alphabet en minuscules."""
        assert encode("abcdefghijklmnopqrstuvwxyz") == "nopqrstuvwxyzabcdefghijklm"

    def test_full_alphabet_uppercase(self):
        """Teste l'encodage de tout l'alphabet en majuscules."""
        assert encode("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == "NOPQRSTUVWXYZABCDEFGHIJKLM"


class TestDecode:
    """Tests pour la fonction decode."""

    def test_simple_text(self):
        """Teste le décodage d'un texte simple."""
        assert decode("nop") == "abc"

    def test_simple_text_uppercase(self):
        """Teste le décodage avec des majuscules."""
        assert decode("NOP") == "ABC"

    def test_mixed_case(self):
        """Teste le décodage avec mélange de majuscules et minuscules."""
        assert decode("UryybJbeyq") == "HelloWorld"

    def test_decoding_reverses_encoding(self):
        """Teste que décoder l'encodage d'un texte le restaure."""
        original = "LunaChiffre est awesome!"
        encoded = encode(original)
        assert decode(encoded) == original


class TestClifford:
    """Tests pour l'interface CLI."""

    def test_module_docstring_exists(self):
        """Vérifie que le docstring du module existe."""
        import src.chiffre as chiffre
        assert chiffre.__doc__ is not None
        assert "LunaChiffre" in chiffre.__doc__

    def test_functions_exist(self):
        """Vérifie que les fonctions encode et decode existent."""
        import src.chiffre as chiffre
        assert hasattr(chiffre, 'encode')
        assert hasattr(chiffre, 'decode')
        assert callable(chiffre.encode)
        assert callable(chiffre.decode)