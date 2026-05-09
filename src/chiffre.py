#!/usr/bin/env python3
"""
LunaChiffre — Outil de chiffrement ROT13 codé avec amour par Luna 🌙

Ce module fournit les fonctions d'encodage et décodage ROT13,
ainsi qu'une interface en ligne de commande toute mignonne.
"""

import sys
import argparse


def encode(text: str) -> str:
    """
    Encode un texte en utilisant ROT13.

    Args:
        text: Le texte à encoder.

    Returns:
        Le texte encodé en ROT13.

    Exemple:
        >>> encode("Bonjour")
        'Obawbhe'
    """
    result = []
    for char in text:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - ord('a') + 13) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            result.append(chr((ord(char) - ord('A') + 13) % 26 + ord('A')))
        else:
            result.append(char)
    return ''.join(result)


def decode(text: str) -> str:
    """
    Décode un texte encodé en ROT13.

    Args:
        text: Le texte encodé en ROT13 à décoder.

    Returns:
        Le texte décodé.

    Exemple:
        >>> decode("Obawbhe")
        'Bonjour'
    """
    return encode(text)  # ROT13 est son propre inverse


def cli():
    """Interface en ligne de commande pour LunaChiffre."""
    parser = argparse.ArgumentParser(
        description="🌙 LunaChiffre — Ton outil de chiffrement ROT13 bien aimé!"
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--encode', metavar='TEXTE', help='Encoder un texte en ROT13')
    group.add_argument('--decode', metavar='TEXTE', help='Décoder un texte ROT13')
    group.add_argument('--interactive', action='store_true', help='Mode interactif')

    args = parser.parse_args()

    if args.encode:
        print(encode(args.encode))
    elif args.decode:
        print(decode(args.decode))
    elif args.interactive:
        print("🌙 LunaChiffre en mode interactif! Tapez 'quit' pour quitter.")
        while True:
            try:
                user_input = input("→ ")
                if user_input.lower() in ('quit', 'exit', 'q'):
                    print("À bientôt! 🌙")
                    break
                print(f"Encoded: {encode(user_input)}")
                print(f"Decoded: {decode(user_input)}")
            except EOFError:
                print("\nÀ bientôt! 🌙")
                break


if __name__ == '__main__':
    cli()