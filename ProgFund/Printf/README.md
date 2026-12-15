_This activity has been created as part of the 42 curriculum by nfavier._

# ft_printf

## Description

`ft_printf` is a reimplementation of the libc `printf` function, packaged as a static library (`libftprintf.a`) that may be linked to any forthcoming projects.

The goal is to understand variadic functions (`stdarg.h`), format-string parsing, and base conversion, while mimicking the real `printf` output and return value byte for byte.

Prototype:

```c
int ft_printf(const char *format, ...);
```

Supported conversions:

| Conversion | Output |
|---|---|
| `%c` | a single character |
| `%s` | a string (`(null)` if the pointer is `NULL`) |
| `%p` | a pointer address in hexadecimal, prefixed with `0x` (`(nil)` if `NULL`) |
| `%d` / `%i` | a signed decimal integer |
| `%u` | an unsigned decimal integer |
| `%x` / `%X` | an unsigned hexadecimal integer, lowercase / uppercase |
| `%%` | a literal percent sign |

The return value is the number of characters printed, as with the original, or `-1` if a `write` fails.

### Algorithm and data structure

**Main loop and dispatch:**

```mermaid
flowchart TD
    A(["ft_printf(format, ...)"]) --> B{"format[i]"}
    B -- "end of string" --> Z(["return count"])
    B -- "'%' + next char" --> C["dispatch(format[++i], &ap)"]
    B -- "anything else, incl. lone trailing '%'" --> D["write(format[i])"]
    C -- "c" --> W1["write the char"]
    C -- "s" --> S["put_str"]
    C -- "p" --> P["put_ptr: '0x' + put_base"]
    C -- "d / i" --> I["put_int: sign + put_base"]
    C -- "u / x / X" --> PB["put_base"]
    C -- "'%'" --> W2["write '%'"]
    C -- "unknown" --> N["print nothing"]
    D & W1 & S & P & I & PB & W2 & N --> R{"ret == -1 ?"}
    R -- "yes" --> F(["return -1"])
    R -- "no" --> G["count += ret, i++"] --> B
```

The `va_list` is passed to `dispatch()` by pointer, so every `va_arg` call advances the same list that `ft_printf` owns.

`put_base()` is shared by `%d`, `%i`, `%u`, `%x`, `%X` and `%p`; only the base string differs (`BASE_10`, `BASE_16`, `BASE_16_UP`). For signed integers, `put_int()` widens the value to a `long` before negating it, so `INT_MIN` does not overflow.

**Data structure:** a fixed-size `char[65]` array on the stack, used as the digit buffer. 64 characters is enough for the longest possible `unsigned long` (64 bits in base 2), so the buffer can never overflow, whatever the base. Besides that, the only state is the `va_list` and the character count.

**Why this approach:**
- _Stack buffer over `malloc`:_ there is no allocation, so nothing can leak or fail.
- _One `write` per number over one per digit:_ fewer system calls, and the buffer lives only for a single conversion, so it is not the global buffering that the subject forbids.
- _Iterative conversion with a reversal over recursion:_ no recursion depth, and the digits end up in one contiguous block ready for `write`.
- _One dispatcher, one function per conversion:_ each function stays short and fits the Norm. Adding a conversion means one new branch and one new function.

_A lone trailing `%` is printed as is; unsupported flags and conversions (`% d`, `%f`, `...`) are simply ignored for now._

## Instructions

### Build

```bash
make        # builds libft, then libftprintf.a
make clean  # removes object files
make fclean # removes object files and the library
make re     # fclean + make
```

### Use in a project

```c
#include "ft_printf.h"

int main(void)
{
	ft_printf("Hello %s, you are %d\n", "boss", 20);
	return (0);
}
```

```bash
cc -Wall -Wextra -Werror main.c -L. -lftprintf -Iincludes
./a.out
```

Library flags must come **after** the source files on the command line, or the linker will report undefined references.

### Testing

Tested against the real `printf` with [Tripouille/printfTester](https://github.com/Tripouille/printfTester).

## Resources

- `man 3 printf` — reference behavior for every conversion
- `man 3 stdarg` — `va_start`, `va_arg`, `va_end`
- ISO C standard, section 7.21.6.1 (*The fprintf function*) — what is defined and what is undefined behavior
- [Tripouille/printfTester](https://github.com/Tripouille/printfTester)
- Peer discussions at 42 Paris about edge cases and functionality

### AI usage

Claude Opus 5.5 was used as a sounding board, not to write any of the library's code: only to clarify a few concepts (the lone trailing `%`, the `' '` flag in the real `printf`, and a point about `va_arg`) and to produce an early draft of this README.

_All implementation code was written and tested by me._
