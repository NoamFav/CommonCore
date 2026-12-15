_This activity has been created as part of the 42 curriculum by nfavier._

# get_next_line

## Description

```c
char	*get_next_line(int fd);
```

Returns the next line from a file descriptor, one line per call. The catch is that `read()` has no idea what a line is. It hands back `BUFFER_SIZE` bytes cut wherever it feels like, and there's no going back: `lseek` is forbidden, and you can't seek a pipe anyway. So anything read past the current line has to survive somewhere until the next call.

That somewhere is a `static` variable, which is the real point of the project: keep state between calls, and don't leak a single byte while doing it.

```mermaid
flowchart LR
    FD[("fd<br/>file, stdin, pipe")]
    ST["static stash<br/>bytes read, not yet returned"]
    CA(["caller"])

    FD -- "read(): BUFFER_SIZE bytes,<br/>cut anywhere" --> ST
    ST -- "exactly one line" --> CA
    ST -. "leftover waits<br/>for the next call" .-> ST

    classDef io fill:#0969da,stroke:#0550ae,color:#fff
    classDef mem fill:#8250df,stroke:#6639ba,color:#fff
    class FD,CA io
    class ST mem
```

| Situation                               | You get                 |
| --------------------------------------- | ----------------------- |
| A full line is available                | the line, `\n` included |
| Last line, file doesn't end with `\n`   | the line, without `\n`  |
| Nothing left, read error, invalid input | `NULL`                  |

The whole toolbox is `read`, `malloc` and `free`. No libft, no `lseek`, no globals.

## Instructions

### Files

| File                    | Contents                                                    |
| ----------------------- | ----------------------------------------------------------- |
| `get_next_line.c`       | `get_next_line`, `stash_read`, `stash_flush`                |
| `get_next_line_utils.c` | `expand_buff`, `pop_line`, `gnl_strdup`, `isin`, `free_all` |
| `get_next_line.h`       | Prototypes, the `t_stash` type, default `BUFFER_SIZE`       |

### Compiling

```sh
cc -Wall -Wextra -Werror -D BUFFER_SIZE=42 get_next_line.c get_next_line_utils.c main.c
```

`BUFFER_SIZE` is how many bytes each `read()` asks for. Leave out the `-D` and the header falls back to 42, because of course it does.

### Usage

```c
#include <fcntl.h>
#include <stdio.h>
#include "get_next_line.h"

int	main(void)
{
	int		fd;
	char	*line;

	fd = open("file.txt", O_RDONLY);
	line = get_next_line(fd);
	while (line)
	{
		printf("%s", line);
		free(line);
		line = get_next_line(fd);
	}
	close(fd);
	return (0);
}
```

Every line you get back is yours, so `free()` it. Pass `0` to read from stdin.

Sanity check: print every line back to back and you should get the original file, byte for byte.

```sh
./a.out file.txt | cmp - file.txt && echo OK
```

## Algorithm

### State

Everything lives in one `static` struct inside `get_next_line()`. Static storage starts out zeroed, so the first call finds an empty stash without a single line of setup.

```c
typedef struct s_stash
{
	char	*data;	/* heap buffer: bytes read but not yet returned */
	size_t	len;	/* bytes held in data */
	size_t	cap;	/* capacity (the allocation is cap + 1, room for '\0') */
	ssize_t	index;	/* offset of '\n' from scan, -1 if none */
	size_t	scan;	/* where the next '\n' search starts */
	ssize_t	n;		/* last read() return value */
}	t_stash;
```

`len` and `cap` are separate on purpose. The stash is a growable array (think vector), so it doesn't get reallocated to the exact byte on every read.

### One call

Each call goes around this loop until it has something to return:

```mermaid
flowchart TD
    START(["get_next_line(fd)"]) --> VALID{"fd and BUFFER_SIZE<br/>valid?"}
    VALID -- no --> NULL1(["return NULL"])
    VALID -- yes --> ROOM{"free space below<br/>BUFFER_SIZE?"}

    ROOM -- yes --> GROW["expand_buff<br/>cap = max(cap + cap/2,<br/>len + BUFFER_SIZE)"]
    GROW --> FIND
    ROOM -- no --> FIND{"newline found<br/>from scan onward?"}

    FIND -- yes --> POP["pop_line<br/>copy the line out,<br/>shift the rest to the front,<br/>scan = 0"]
    POP --> RLINE(["return line"])

    FIND -- no --> READ["scan = len<br/>n = read(fd, data + len,<br/>BUFFER_SIZE)"]
    READ --> N{"n ?"}

    N -- "0 and stash empty,<br/>or -1" --> FREE["free_all<br/>free data, zero the stash"]
    FREE --> NULL2(["return NULL"])

    N -- "0 and stash<br/>not empty" --> HAND["stash_flush<br/>hand the buffer itself<br/>to the caller, zero the stash"]
    HAND --> RLAST(["return last line"])

    N -- "n > 0" --> APPEND["len += n<br/>terminate data"]
    APPEND -- "loop" --> ROOM

    classDef ok fill:#1f883d,stroke:#1a7f37,color:#fff
    classDef ko fill:#cf222e,stroke:#a40e26,color:#fff
    classDef sys fill:#0969da,stroke:#0550ae,color:#fff
    class RLINE,RLAST ok
    class NULL1,NULL2 ko
    class READ sys
```

If a `malloc` fails anywhere along the way, the stash gets freed and you get `NULL`.

### Example trace

File: `hi↵there↵yo` (11 bytes, no trailing newline, `↵` = `\n`), with `BUFFER_SIZE = 4`. Small enough to follow by hand, awkward enough to hit every branch.

```mermaid
sequenceDiagram
    participant C as caller
    participant G as get_next_line
    participant R as read()

    Note over G: stash: empty
    C->>G: call 1
    G->>R: read 4
    R-->>G: hi↵t
    G-->>C: hi↵
    Note over G: stash: t

    C->>G: call 2
    G->>R: read 4
    R-->>G: here
    G->>R: read 4
    R-->>G: ↵yo
    G-->>C: there↵
    Note over G: stash: yo

    C->>G: call 3
    G->>R: read 4
    R-->>G: 0 (EOF)
    G-->>C: yo (the buffer itself, no copy)
    Note over G: stash: empty

    C->>G: call 4
    G->>R: read 4
    R-->>G: 0 (EOF)
    G-->>C: NULL
```

### Why this design

The usual way to do this is to `strjoin` the stash with every new read. It works, and it also re-copies the entire stash each time, so a long line at `BUFFER_SIZE = 1` goes quadratic. I wanted linear, and everything below follows from that.

| Choice                                       | What it buys                                                                               |
| -------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Capacity grows by ×1.5                       | Appends are amortized O(1), so a line of length _n_ costs O(n) of copying instead of O(n²) |
| `scan` remembers where the search stopped    | No byte gets checked for `\n` twice, even at `BUFFER_SIZE = 1`                             |
| Leftover shifted in place, `cap` kept        | Once the buffer is warm, the only `malloc` per call is the line you get back               |
| Search before reading                        | If a full line is already sitting in the stash, there's no syscall at all                  |
| `read()` writes straight into the heap stash | No stack buffer, so `BUFFER_SIZE = 10000000` is a non-event and not a segfault             |
| Allocation is `cap + 1`                      | The `'\0'` always has a seat, even when the buffer is full                                 |
| `max(cap + cap / 2, len + BUFFER_SIZE)`      | Every growth fits a full read, first call included (1.5 times a `cap` of 0 is still 0)     |
| Last line is the buffer itself               | It's already a valid string, so nothing gets copied at EOF                                 |
| Newline index is `ssize_t`                   | `-1` (not found) can't be mistaken for `0` (empty line)                                    |

### Limits

- The buffer never shrinks mid-file. It gets freed at EOF or on error.
- Stop calling before EOF and the stash stays allocated until exit. It's still reachable through the static, so it's a squatter and not a leak.
- One static stash, so one fd at a time. Interleaving fds isn't supported, and the mandatory part doesn't ask for it.
- Binary files and files modified between calls are undefined behaviour, as the subject says.

## Resources

- [Storage duration in C (cppreference)](https://en.cppreference.com/w/c/language/storage_duration): how `static` locals persist between calls
- [read(2) (man7)](https://man7.org/linux/man-pages/man2/read.2.html): return values, EOF, short reads
- [Dynamic array (Wikipedia)](https://en.wikipedia.org/wiki/Dynamic_array): amortized cost of geometric growth
- [Tripouille/gnlTester](https://github.com/Tripouille/gnlTester): community test suite used for validation
- macOS `leaks` and Linux `valgrind`: leak checking

### Use of AI

Claude Opus 5.5 was used as a sounding board: to clarify concepts (file descriptor offsets, `read()` return values and EOF, static storage, `size_t` vs `ssize_t`) and to review my mallocs, flagging issues that I then fixed myself. It also drafted this README.

The implementation of `get_next_line()` and its helpers, and the choice of a growable buffer, are my own work.
