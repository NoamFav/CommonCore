/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

static void *free_list(char **output, size_t i) {
  while (i-- > 0)
    free(output[i]);
  free(output);
  return (NULL);
}

static size_t count_words(const char *str, char c) {
  size_t count;
  int in_word;

  count = 0;
  in_word = 0;
  while (*str) {
    if (*str != c && !in_word) {
      count++;
      in_word = 1;
    } else if (*str == c)
      in_word = 0;
    str++;
  }
  return (count);
}

static size_t nf_wordlen(const char *str, char c) {
  size_t start;

  start = 0;
  while (str[start] && !(str[start] == c))
    start++;
  return (start);
}

char **nf_split(const char *str, char c) {
  char **output;
  size_t start;
  size_t i;

  i = 0;
  output = malloc((count_words(str, c) + 1) * sizeof(char *));
  if (!output)
    return (NULL);
  while (*str) {
    while (*str && *str == c)
      str++;
    start = nf_wordlen(str, c);
    if (start > 0) {
      output[i] = nf_substr(str, 0, start);
      if (!output[i])
        return (free_list(output, i));
      i++;
    }
    str += start;
  }
  output[i] = NULL;
  return (output);
}
