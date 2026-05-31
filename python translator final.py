from deep_translator import GoogleTranslator

def translate_text(text, target_language, source_language="auto"):
    """
    Translate text to the target language.
    
    Args:
        text: The text to translate
        target_language: Language code (e.g., 'es', 'fr', 'de', 'ja', 'ar')
        source_language: Source language code or 'auto' for auto-detection
    
    Returns:
        Translated text string
    """
    translator = GoogleTranslator(source=source_language, target=target_language)
    return translator.translate(text)

def list_languages():
    """Print all supported language codes."""
    langs = GoogleTranslator.get_supported_languages(as_dict=True)
    for name, code in sorted(langs.items()):
        print(f"{name:<25} → {code}")

def main():
    print("=== Translator App ===")
    print("Type 'quit' to exit | Type 'langs' to list supported languages\n")

    while True:
        text = input("Enter text to translate: ").strip()

        if text.lower() == "quit":
            print("Goodbye!")
            break
        if text.lower() == "langs":
            list_languages()
            continue
        if not text:
            continue

        target = input("Target language code (e.g. es, fr, de, ja): ").strip().lower()
        if not target:
            print("No language entered. Try again.\n")
            continue

        source = input("Source language code (press Enter for auto-detect): ").strip().lower()
        if not source:
            source = "auto"

        try:
            result = translate_text(text, target, source)
            print(f"\n✓ Translation ({source} → {target}):")
            print(f"  {result}\n")
        except Exception as e:
            print(f"\n✗ Error: {e}")
            print("  Check the language code and try again.\n")

if __name__ == "__main__":
    main()
