[Português](README.md) · **English**

# Python algorithm to update an allow list

> **Context:** Google Cybersecurity Professional Certificate (Automate Cybersecurity Tasks with Python course)
> **Skills:** Python, opening and writing files, lists, `for` loop, `if` conditional

## Project description

In this activity, I work in security at a company that only lets some IP addresses access restricted content. These IPs are in the file `allow_list.txt`. When an IP loses access, it has to leave this list.

I wrote a Python script that takes these IPs out of the file, so I do not have to delete them one by one.

I am adopting the good practice of writing code in English, from the variable names to the messages on the screen. It is also a way to improve my English while I study.

The activity document is in [`file-update-algorithm-en.pdf`](file-update-algorithm-en.pdf), and the code is in [`codigo/update_allow_list.py`](codigo/update_allow_list.py).

## The code

![Full code in VS Code](prints/codigo-completo.png)

| Part | What it does |
|---|---|
| `with open(import_file, "r") as file:` | Opens the file only to read. `with` closes the file by itself at the end |
| `file.read()` | Reads everything and gives it back as one single text |
| `ip_addresses.split()` | Separates the text and creates a list, with one IP in each position |
| `for element in remove_list:` | Goes through the IPs that have to leave, one at a time |
| `if element in ip_addresses:` | Checks whether the IP is in the list, to avoid an error |
| `ip_addresses.remove(element)` | Takes the IP out of the list |
| `"\n".join(ip_addresses)` | Joins the list into a text again, with one IP per line |
| `file.write(ip_addresses)` | Saves the new list to the file |

`.remove()` only takes out the first value it finds. It works here because there are no repeated IPs in the list.

## Testing

The code was run in VS Code, with Python 3.15.2. The IPs are examples, not the ones from the lab.

![Terminal output](prints/saida-no-terminal.png)

The list had [17 IPs before](codigo/allow_list-antes.txt) and [13 after](codigo/allow_list-depois.txt). The 4 IPs from `remove_list` are gone.

## What I learned

- Text and list are different things in Python. To take out an IP, I first had to turn the text into a list with `.split()`.
- `"w"` deletes what was in the file before writing. If I make a mistake in this part, I can lose the list, so it is good to keep a copy.
- Putting `print()` between the parts helps to see what the code is doing.

## Document pages

![Page 1](page-1-en.png)

![Page 2](page-2-en.png)

![Page 3](page-3-en.png)
