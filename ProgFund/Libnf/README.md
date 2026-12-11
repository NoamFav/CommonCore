<div align="center">

<h1>libnf</h1>

<p><strong>My personal C standard library.</strong></p>

<p>
  <img alt="C" src="https://img.shields.io/badge/-C-A8B9CC?style=flat-square&logo=c&logoColor=black">
  <a href="LICENSE"><img alt="license: Apache 2.0" src="https://img.shields.io/badge/license-Apache%202.0-D22128?style=flat-square&logo=apache&logoColor=white"></a>
</p>

<p>
  <a href="#features">Features</a> ·
  <a href="#getting-started">Getting started</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#api-reference">API reference</a> ·
  <a href="#project-layout">Project layout</a>
</p>

</div>

A small C standard library of my own, built as a static archive (`libnf.a`).

libnf started out as **libft**, the first project of the 42 curriculum, where you
reimplement part of libc from scratch. I've since repurposed it as my personal
toolkit: functions renamed from `ft_*` to `nf_*`, sources split into modules,
and my own `printf` and `get_next_line` included in the same archive.

## Features

- **libc reimplementations**: character checks, string and memory functions,
  `atoi`, `calloc`, `strdup`
- **Extra string utilities**: `substr`, `strjoin`, `strtrim`, `split`, `itoa`,
  `strmapi`, `striteri`
- **Singly linked list**: a generic `t_list` and the usual operations on it
- **`nf_printf`**: a minimal `printf` supporting `c s p d i u x X %`
- **`get_next_line`**: reads a file descriptor one line at a time
- **No dependencies** beyond `malloc`, `free`, `read` and `write`

## Getting started

### Requirements

- A C compiler (`cc`; tested with clang)
- GNU Make
- `ar`

### Build

```sh
git clone https://github.com/NoamFav/Libnf.git
cd Libnf
make
```

This produces `libnf.a` at the root of the repository. Compilation uses
`-Wall -Wextra -Werror` and runs in parallel on all available cores.

| Target        | Description                                   |
| ------------- | --------------------------------------------- |
| `make`        | Build `libnf.a`                               |
| `make clean`  | Remove the `obj/` directory                   |
| `make fclean` | Remove `obj/` and `libnf.a`                   |
| `make re`     | Rebuild everything from scratch               |
| `make V=1`    | Print the full compiler commands              |

## Usage

Include the headers you need and link against the archive:

```c
#include <fcntl.h>
#include <stdlib.h>
#include "libnf.h"
#include "printf.h"
#include "get_next_line.h"

int main(void)
{
    char **words = nf_split("hello from libnf", ' ');

    for (int i = 0; words[i]; i++)
    {
        nf_printf("[%d] %s\n", i, words[i]);
        free(words[i]);
    }
    free(words);

    int   fd = open("notes.txt", O_RDONLY);
    char *line;

    while ((line = get_next_line(fd)))
    {
        nf_putstr_fd(line, 1);
        free(line);
    }
    return (0);
}
```

```sh
cc -Wall -Wextra -Werror -I path/to/Libnf/includes main.c \
   -L path/to/Libnf -lnf -o demo
```

### `get_next_line` buffer size

`get_next_line` reads `BUFFER_SIZE` bytes per call to `read` (default `42`). To
change it, rebuild the library with the macro defined:

```sh
make re CFLAGS="-Wall -Wextra -Werror -D BUFFER_SIZE=1024"
```

## API reference

All functions behave like their libc counterparts unless stated otherwise.
Functions that return a new string or array allocate it with `malloc`; the
caller owns it and must `free` it.

### Character checks — `libnf.h`

| Function     | Description                          |
| ------------ | ------------------------------------ |
| `nf_isalpha` | Letter (`a-z`, `A-Z`)                |
| `nf_isdigit` | Decimal digit                        |
| `nf_isalnum` | Letter or digit                      |
| `nf_isascii` | 7-bit ASCII value (`0`–`127`)        |
| `nf_isprint` | Printable character, space included  |
| `nf_toupper` | Convert to uppercase                 |
| `nf_tolower` | Convert to lowercase                 |

### Strings — `libnf.h`

| Function      | Description                                                         |
| ------------- | ------------------------------------------------------------------- |
| `nf_strlen`   | Length of a string                                                  |
| `nf_strlcpy`  | Size-bounded copy, NUL-terminated when `size > 0`                   |
| `nf_strlcat`  | Size-bounded concatenation                                          |
| `nf_strchr`   | First occurrence of a character                                     |
| `nf_strrchr`  | Last occurrence of a character                                      |
| `nf_strncmp`  | Compare at most `n` characters                                      |
| `nf_strnstr`  | Find a substring within the first `len` bytes                       |
| `nf_strdup`   | Allocate a copy of a string                                         |
| `nf_atoi`     | Parse an `int` from a string                                        |
| `nf_substr`   | Allocate up to `len` chars starting at `start` (empty if past end)  |
| `nf_strjoin`  | Allocate the concatenation of two strings                           |
| `nf_strtrim`  | Allocate a copy with characters from `set` trimmed at both ends     |
| `nf_split`    | Split on a delimiter into a `NULL`-terminated array of strings      |
| `nf_itoa`     | Allocate the decimal representation of an `int`                    |
| `nf_strmapi`  | Allocate a new string by applying `f(index, char)` to each char     |
| `nf_striteri` | Apply `f(index, &char)` to each char in place                       |

### Memory — `libnf.h`

| Function     | Description                                  |
| ------------ | -------------------------------------------- |
| `nf_memset`  | Fill memory with a byte                      |
| `nf_bzero`   | Zero out memory                              |
| `nf_memcpy`  | Copy memory (non-overlapping)                |
| `nf_memmove` | Copy memory (overlap-safe)                   |
| `nf_memchr`  | Find a byte in memory                        |
| `nf_memcmp`  | Compare two memory areas                     |
| `nf_calloc`  | Allocate zero-initialised memory             |

### File descriptor output — `libnf.h`

| Function         | Description                                  |
| ---------------- | -------------------------------------------- |
| `nf_putchar_fd`  | Write a character to `fd`                    |
| `nf_putstr_fd`   | Write a string to `fd`                       |
| `nf_putendl_fd`  | Write a string followed by a newline to `fd` |
| `nf_putnbr_fd`   | Write an `int` in decimal to `fd`            |

### Linked list — `libnf.h`

```c
typedef struct s_list
{
    void          *content;
    struct s_list *next;
}   t_list;
```

| Function          | Description                                                     |
| ----------------- | --------------------------------------------------------------- |
| `nf_lstnew`       | Allocate a new node holding `content`                           |
| `nf_lstadd_front` | Add a node at the start of the list                             |
| `nf_lstadd_back`  | Add a node at the end of the list                               |
| `nf_lstsize`      | Count the nodes in the list                                     |
| `nf_lstlast`      | Return the last node                                            |
| `nf_lstdelone`    | Free one node, using `del` on its content (skipped if `NULL`)   |
| `nf_lstclear`     | Free every node from the given one onward and set it to `NULL`  |
| `nf_lstiter`      | Apply `f` to the content of every node                          |
| `nf_lstmap`       | Build a new list from `f(content)`; cleans up with `del` on failure |

### `nf_printf` — `printf.h`

```c
int nf_printf(const char *format, ...);
```

Writes to standard output and returns the number of characters printed, or
`-1` if a write fails.

| Conversion | Output                                         |
| ---------- | ---------------------------------------------- |
| `%c`       | Character                                      |
| `%s`       | String (`(null)` for a `NULL` pointer)         |
| `%p`       | Pointer in hex with `0x` prefix (`(nil)` for `NULL`) |
| `%d` `%i`  | Signed decimal integer                         |
| `%u`       | Unsigned decimal integer                       |
| `%x` `%X`  | Unsigned hexadecimal, lowercase / uppercase    |
| `%%`       | A literal `%`                                  |

Flags, field width and precision are not supported. An unknown conversion is
printed as-is without consuming an argument, so `%q` prints `%q` and `%5d`
prints `%5d`.

### `get_next_line` — `get_next_line.h`

```c
char *get_next_line(int fd);
```

Returns the next line read from `fd`, including its trailing `\n` if there is
one, or `NULL` at end of file or on error. The returned line must be freed by
the caller. It keeps a single internal buffer, so read one file descriptor
through to the end before switching to another.

## Project layout

```
.
├── includes/
│   ├── libnf.h          # core library + t_list
│   ├── printf.h         # nf_printf
│   └── get_next_line.h  # get_next_line + BUFFER_SIZE
├── src/
│   ├── fd/              # nf_put*_fd
│   ├── gnl/             # get_next_line
│   ├── lst/             # linked list
│   ├── memory/          # mem*, bzero, calloc
│   ├── other/           # atoi, itoa, toupper, tolower
│   ├── printf/          # nf_printf
│   ├── str/             # string functions
│   └── type/            # is* character checks
├── Makefile
├── LICENSE
└── NOTICE
```

## License

libnf is licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE)
for attribution.

Originally written as the libft project at [42](https://42.fr).
