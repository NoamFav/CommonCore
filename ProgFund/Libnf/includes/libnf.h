/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#ifndef LIBNF_H
#define LIBNF_H

#include <stdlib.h>
#include <unistd.h>

typedef struct s_list {
  void *content;
  struct s_list *next;
} t_list;

/* Part 1: libc */
int nf_isalpha(int c);
int nf_isdigit(int c);
int nf_isalnum(int c);
int nf_isascii(int c);
int nf_isprint(int c);
size_t nf_strlen(const char *s);
void *nf_memset(void *s, int c, size_t n);
void nf_bzero(void *s, size_t n);
void *nf_memcpy(void *dest, const void *src, size_t n);
void *nf_memmove(void *dest, const void *src, size_t n);
size_t nf_strlcpy(char *dst, const char *src, size_t size);
size_t nf_strlcat(char *dst, const char *src, size_t size);
int nf_toupper(int c);
int nf_tolower(int c);
char *nf_strchr(const char *s, int c);
char *nf_strrchr(const char *s, int c);
int nf_strncmp(const char *s1, const char *s2, size_t n);
void *nf_memchr(const void *s, int c, size_t n);
int nf_memcmp(const void *s1, const void *s2, size_t n);
char *nf_strnstr(const char *big, const char *little, size_t len);
int nf_atoi(const char *nptr);
void *nf_calloc(size_t nmemb, size_t size);
char *nf_strdup(const char *s);

/*  Part 2  */
char *nf_substr(char const *s, unsigned int start, size_t len);
char *nf_strjoin(char const *s1, char const *s2);
char *nf_strtrim(char const *s1, char const *set);
char **nf_split(char const *s, char c);
char *nf_itoa(int n);
char *nf_strmapi(char const *s, char (*f)(unsigned int, char));
void nf_striteri(char *s, void (*f)(unsigned int, char *));
void nf_putchar_fd(char c, int fd);
void nf_putstr_fd(char *s, int fd);
void nf_putendl_fd(char *s, int fd);
void nf_putnbr_fd(int n, int fd);

/*  Part 3: Linked list  */
t_list *nf_lstnew(void *content);
void nf_lstadd_front(t_list **lst, t_list *new_node);
unsigned int nf_lstsize(t_list *lst);
t_list *nf_lstlast(t_list *lst);
void nf_lstadd_back(t_list **lst, t_list *new_node);
void nf_lstdelone(t_list *lst, void (*del)(void *));
void nf_lstclear(t_list **lst, void (*del)(void *));
void nf_lstiter(t_list *lst, void (*f)(void *));
t_list *nf_lstmap(t_list *lst, void *(*f)(void *), void (*del)(void *));

#endif
