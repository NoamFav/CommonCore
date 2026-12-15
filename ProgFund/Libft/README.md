_This activity has been created as part of the 42 curriculum by nfavier._

<div align="center">

<h1>libft</h1>

<p><strong>The original libft, as submitted.</strong></p>

<p>
  <img alt="C" src="https://img.shields.io/badge/-C-A8B9CC?style=flat-square&logo=c&logoColor=black">
  <img alt="42: common core" src="https://img.shields.io/badge/42-common%20core-000000?style=flat-square&logo=42&logoColor=white">
  <a href="LICENSE"><img alt="license: Apache 2.0" src="https://img.shields.io/badge/license-Apache%202.0-D22128?style=flat-square&logo=apache&logoColor=white"></a>
  <img alt="status: archived" src="https://img.shields.io/badge/status-archived-lightgrey?style=flat-square">
</p>

<p>
  <a href="#description">Description</a> ·
  <a href="#instructions">Instructions</a>
</p>

</div>

## Description

libft is the first project of the 42 common core: a static C library (`libft.a`) that
reimplements part of the C standard library, adds extra string and linked-list helpers, and
is reused in later projects. This version also bundles my `ft_printf` and `get_next_line`.

> [!NOTE]
> This is the original `ft_*` version, kept as submitted. It has since evolved into
> [libnf](https://github.com/NoamFav/Libnf), which renames the functions to `nf_*` and is
> where development continues.

| Module | Functions |
| --- | --- |
| Character checks | `ft_isalpha`, `ft_isdigit`, `ft_isalnum`, `ft_isascii`, `ft_isprint`, `ft_toupper`, `ft_tolower` |
| Strings | `ft_strlen`, `ft_strlcpy`, `ft_strlcat`, `ft_strchr`, `ft_strrchr`, `ft_strncmp`, `ft_strnstr`, `ft_strdup`, `ft_atoi`, `ft_itoa`, `ft_substr`, `ft_strjoin`, `ft_strtrim`, `ft_split`, `ft_strmapi`, `ft_striteri` |
| Memory | `ft_memset`, `ft_bzero`, `ft_memcpy`, `ft_memmove`, `ft_memchr`, `ft_memcmp`, `ft_calloc` |
| Output | `ft_putchar_fd`, `ft_putstr_fd`, `ft_putendl_fd`, `ft_putnbr_fd` |
| Linked list | `ft_lstnew`, `ft_lstadd_front`, `ft_lstadd_back`, `ft_lstsize`, `ft_lstlast`, `ft_lstdelone`, `ft_lstclear`, `ft_lstiter`, `ft_lstmap` |
| Extras | `ft_printf`, `get_next_line` |

## Instructions

```bash
make          # builds libft.a
make clean    # removes object files
make fclean   # removes object files and libft.a
make re       # rebuilds from scratch
```

Link it into a program:

```bash
cc -Wall -Wextra -Werror -I includes main.c -L. -lft
```

## Resources

- The C standard library man pages (`man 3 strlcpy`, `man 3 memmove`, and so on), the
  reference behavior for each function
- The 42 libft subject

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
