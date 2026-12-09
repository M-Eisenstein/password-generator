## Password Generator

A simple password generator I wrote Python, with a matching web version that runs in the browser.

Try it in your browser: [https://m-eisenstein.github.io/password-generator/](https://m-eisenstein.github.io/password-generator/)


You choose the length and which kinds of characters to use. The program builds a random password, with multible layers of randimizing, optionally splits it with dashes, and says roughly how strong it is.


## Files

| File | What it is |
| --- | --- |
| `Generator.py` | The Python command-line version |
| `index.html` | The web version, a line-by-line translation of `Generator.py` |

## Run the Python version

You need Python 3. On a Mac, check with `python3 --version`.

```
python3 Generator.py
```

## Example
Answer the prompts:

```
How long do you want your password? 12
Do you want lowercase? (y/n) y
Do you want uppercase? (y/n) y
Do you want digits? (y/n) y
Do you want symbols? (y/n) y
Add a dash every 6 characters? (y/n) y
Your password is normal, about 79 bits.
Your Password Is:
FI`ug5-)J35&Q
Type "new" for another password or "quit" to exit: quit
```

## Run the web version

Open `index.html` in any browser. It works the same way as the Python: type an answer and press Enter. The password appears in its own box, and typing `new` replaces it with a new one.
