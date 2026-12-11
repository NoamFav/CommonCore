/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strmapi(char const *s, char (*f)(unsigned int, char)) {
  size_t len;
  unsigned int i;
  char *out;

  i = (unsigned int)-1;
  len = nf_strlen(s);
  out = malloc(len * sizeof(char) + 1);
  if (!out)
    return (NULL);
  while (s[++i])
    out[i] = (*f)(i, s[i]);
  out[i] = '\0';
  return (out);
}
