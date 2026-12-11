from os import environ, makedirs
from os.path import join


def emit_recipe():
    text = ("Brown 2 tbsp salted butter over medium heat; "
            + "add 250g cooked gnocchi and 6 sage leaves. "
            + "Fry 3 min, turning, for crisp edges and nutty sage butter.")
    assert 1 <= len(text) <= 160, 'Recipe must contain 1–160 characters'
    assert '\r' not in text and '\n' not in text, 'Recipe must be one line'
    assert not any(mark in text.casefold() for mark in ('http', 'www')), 'Links are forbidden'
    destination = environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    makedirs(destination, exist_ok=True)
    with open(join(destination, 'entry.txt'), 'wb') as stream:
        stream.write(text.encode('utf-8'))


if __name__ == '__main__': emit_recipe()
