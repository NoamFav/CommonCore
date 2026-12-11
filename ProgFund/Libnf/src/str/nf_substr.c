/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_substr(char const *s, unsigned int start, size_t len) {
  char *out;
  size_t size;
  size_t left;

  size = nf_strlen(s);
  if (start >= size)
    return (nf_calloc(1, 1));
  left = size - start;
  if (len < left)
    size = len;
  else
    size = left;
  out = malloc(size * sizeof(char) + 1);
  if (!out)
    return (NULL);
  nf_strlcpy(out, s + start, size + 1);
  return (out);
}
