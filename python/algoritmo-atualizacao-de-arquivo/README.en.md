[Português](README.md) · **English**

# Python algorithm to update an allow list

> **Context:** Google Cybersecurity Professional Certificate (Automate Cybersecurity Tasks with Python course)
> **Skills:** Python, file handling, lists, loops, conditionals, access control automation

## Project description

In this activity, I worked as a security analyst at an organization that controls access to restricted content by IP address. The IP addresses with permission are in the `allow_list.txt` file, the allow list. I also received a remove list (`remove_list`) with the IP addresses that should no longer have access.

I created a Python algorithm that opens the file, removes these IP addresses and saves the updated list. Doing this by hand is slow and easy to get wrong. With the algorithm, the update is fast and always the same.

The completed document is in [`file-update-algorithm-en.pdf`](file-update-algorithm-en.pdf), and the full code is in [`codigo/update_allow_list.py`](codigo/update_allow_list.py).

### Preview

![Page 1](page-1-en.png)

![Page 2](page-2-en.png)

## The algorithm

```python
import_file = "allow_list.txt"

with open(import_file, "r") as file:
    ip_addresses = file.read()

ip_addresses = ip_addresses.split()

for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

ip_addresses = "\n".join(ip_addresses)

with open(import_file, "w") as file:
    file.write(ip_addresses)
```

| Step | Code | What it does |
|---|---|---|
| Open the file | `with open(import_file, "r") as file:` | Opens the list for reading. `with` closes the file automatically at the end of the block |
| Read the content | `file.read()` | Returns the whole file content as a single string |
| Convert to a list | `ip_addresses.split()` | Splits the string at spaces and line breaks, creating a list of IP addresses |
| Go through the remove list | `for element in remove_list:` | Repeats the block for each IP address in the remove list |
| Remove the IP address | `if element in ip_addresses:` and `.remove(element)` | Removes the IP address only if it is there, to avoid an error |
| Write the file | `"\n".join(...)` and `file.write(...)` | Joins the list with one IP address per line and replaces the file content |

**Why `.remove()` works here:** it only deletes the first occurrence of the value. Because the list has no duplicate IP addresses, each removed IP address is gone completely.

## Test I ran

I tested the code with an example file I created myself, with 17 IP addresses, and a remove list with 4 IP addresses. The IP addresses are examples, not the ones from the lab.

| | Number of IP addresses |
|---|---|
| Before ([`allow_list-antes.txt`](codigo/allow_list-antes.txt)) | 17 |
| After ([`allow_list-depois.txt`](codigo/allow_list-depois.txt)) | 13 |

The 4 IP addresses from the remove list were removed, and the others stayed in the same order.

## What I learned

- `with` is the safest way to open files because it closes the file even if an error happens in the middle of the block.
- The `"w"` mode deletes the old content before writing. Because of this, it is important to have the complete list in memory before writing.
- The conditional before `.remove()` keeps the program from stopping when an IP address from the remove list is no longer on the allow list.
- In the test, I noticed that `.join()` does not add a line break after the last IP address. This does not change the result, but it is a detail to remember if another program reads the file.
